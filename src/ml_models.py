"""
Modelos de Machine Learning Avanzados para Sistema de Recomendación
Implementación de algoritmos híbridos y predictivos
"""
import pandas as pd
import numpy as np
from typing import List, Dict, Tuple, Optional, Any
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.decomposition import TruncatedSVD
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score
import logging
from dataclasses import dataclass
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)

@dataclass
class RecommendationResult:
    """Clase para encapsular resultados de recomendación"""
    restaurant_id: str
    name: str
    score: float
    explanation: str
    confidence: float
    category: str
    price_range: str

class BaseRecommender(ABC):
    """Clase base para todos los recomendadores"""
    
    def __init__(self, restaurants_df: pd.DataFrame):
        self.restaurants_df = restaurants_df.copy()
        self.is_fitted = False
    
    @abstractmethod
    def fit(self, **kwargs):
        """Método para entrenar el modelo"""
        pass
    
    @abstractmethod
    def recommend(self, user_profile: Dict, n_recommendations: int = 10) -> List[RecommendationResult]:
        """Método para generar recomendaciones"""
        pass

class ContentBasedRecommender(BaseRecommender):
    """Recomendador basado en contenido usando TF-IDF y similitud de coseno"""
    
    def __init__(self, restaurants_df: pd.DataFrame):
        super().__init__(restaurants_df)
        self.vectorizer = None
        self.feature_matrix = None
        self.scaler = StandardScaler()
    
    def fit(self, text_features: List[str] = None, numerical_features: List[str] = None):
        """
        Entrenar el modelo con características de contenido
        
        Args:
            text_features: Columnas de texto para vectorizar
            numerical_features: Columnas numéricas para normalizar
        """
        logger.info("Entrenando Content-Based Recommender...")
        
        # Características de texto por defecto
        if text_features is None:
            text_features = ['Principal_category', 'Secondary_category']
        
        # Características numéricas por defecto
        if numerical_features is None:
            numerical_features = ['rating', 'review_count']
        
        # Combinar características de texto
        text_data = self.restaurants_df[text_features].fillna('').apply(
            lambda row: ' '.join(row.values.astype(str)), axis=1
        )
        
        # Vectorizar texto con TF-IDF
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.8
        )
        text_features_matrix = self.vectorizer.fit_transform(text_data)
        
        # Preparar características numéricas
        numerical_data = self.restaurants_df[numerical_features].fillna(0)
        numerical_scaled = self.scaler.fit_transform(numerical_data)
        
        # Combinar matrices de características
        from scipy.sparse import hstack
        self.feature_matrix = hstack([
            text_features_matrix,
            numerical_scaled
        ])
        
        self.is_fitted = True
        logger.info(f"Modelo entrenado con {self.feature_matrix.shape[1]} características")
    
    def recommend(self, user_profile: Dict, n_recommendations: int = 10) -> List[RecommendationResult]:
        """
        Generar recomendaciones basadas en perfil de usuario
        
        Args:
            user_profile: Diccionario con preferencias del usuario
            n_recommendations: Número de recomendaciones a generar
            
        Returns:
            Lista de recomendaciones ordenadas por score
        """
        if not self.is_fitted:
            raise ValueError("El modelo no ha sido entrenado. Llama a fit() primero.")
        
        # Crear perfil de usuario como vector
        user_vector = self._create_user_vector(user_profile)
        
        # Calcular similitud de coseno
        similarities = cosine_similarity(user_vector, self.feature_matrix).flatten()
        
        # Obtener top recomendaciones
        top_indices = similarities.argsort()[-n_recommendations:][::-1]
        
        recommendations = []
        for idx in top_indices:
            restaurant = self.restaurants_df.iloc[idx]
            score = similarities[idx]
            
            recommendation = RecommendationResult(
                restaurant_id=str(restaurant.get('id', idx)),
                name=restaurant['name'],
                score=float(score),
                explanation=f"Similitud de contenido: {restaurant['Principal_category']}",
                confidence=min(score * 100, 100.0),
                category=restaurant['Principal_category'],
                price_range=restaurant['price_label']
            )
            recommendations.append(recommendation)
        
        return recommendations
    
    def _create_user_vector(self, user_profile: Dict) -> np.ndarray:
        """Crear vector de perfil de usuario para similitud"""
        # Texto del perfil
        profile_text = f"{user_profile.get('preferencia_alimenticia', '')} {user_profile.get('estrato_socioeconomico', '')}"
        
        # Vectorizar texto
        text_vector = self.vectorizer.transform([profile_text])
        
        # Características numéricas (usar valores promedio)
        numerical_vector = np.array([[4.0, 100]])  # rating promedio, review_count promedio
        
        # Combinar
        from scipy.sparse import hstack
        user_vector = hstack([text_vector, numerical_vector])
        
        return user_vector

class CollaborativeFilteringRecommender(BaseRecommender):
    """Recomendador basado en filtrado colaborativo con Matrix Factorization"""
    
    def __init__(self, restaurants_df: pd.DataFrame):
        super().__init__(restaurants_df)
        self.svd_model = None
        self.user_item_matrix = None
        self.user_encoder = None
        self.item_encoder = None
    
    def fit(self, user_interactions: pd.DataFrame, n_components: int = 50):
        """
        Entrenar modelo de filtrado colaborativo
        
        Args:
            user_interactions: DataFrame con interacciones usuario-item
            n_components: Número de componentes para SVD
        """
        logger.info("Entrenando Collaborative Filtering Recommender...")
        
        # Crear matriz usuario-item
        self.user_item_matrix = user_interactions.pivot_table(
            index='user_id',
            columns='restaurant_id',
            values='rating',
            fill_value=0
        )
        
        # Codificar usuarios y items
        self.user_encoder = {uid: i for i, uid in enumerate(self.user_item_matrix.index)}
        self.item_encoder = {iid: i for i, iid in enumerate(self.user_item_matrix.columns)}
        
        # Aplicar SVD para factorización de matriz
        self.svd_model = TruncatedSVD(n_components=n_components, random_state=42)
        self.svd_model.fit(self.user_item_matrix)
        
        self.is_fitted = True
        logger.info(f"Modelo entrenado con {n_components} componentes")
    
    def recommend(self, user_profile: Dict, n_recommendations: int = 10) -> List[RecommendationResult]:
        """Generar recomendaciones basadas en usuarios similares"""
        if not self.is_fitted:
            raise ValueError("El modelo no ha sido entrenado. Llama a fit() primero.")
        
        # Para usuarios nuevos, usar enfoque basado en contenido
        # Aquí implementamos una versión simplificada
        recommendations = []
        
        # Obtener restaurantes populares como fallback
        popular_restaurants = self.restaurants_df.nlargest(n_recommendations, 'rating')
        
        for _, restaurant in popular_restaurants.iterrows():
            recommendation = RecommendationResult(
                restaurant_id=str(restaurant.get('id', len(recommendations))),
                name=restaurant['name'],
                score=float(restaurant['rating'] / 5.0),  # Normalizar a 0-1
                explanation="Popularidad y calificación alta",
                confidence=75.0,
                category=restaurant['Principal_category'],
                price_range=restaurant['price_label']
            )
            recommendations.append(recommendation)
        
        return recommendations

class HybridRecommender(BaseRecommender):
    """Recomendador híbrido que combina múltiples enfoques"""
    
    def __init__(self, restaurants_df: pd.DataFrame):
        super().__init__(restaurants_df)
        self.content_recommender = ContentBasedRecommender(restaurants_df)
        self.collaborative_recommender = CollaborativeFilteringRecommender(restaurants_df)
        self.weights = {'content': 0.6, 'collaborative': 0.4}
        self.user_preference_model = None
    
    def fit(self, **kwargs):
        """Entrenar todos los modelos componentes"""
        logger.info("Entrenando Hybrid Recommender...")
        
        # Entrenar recomendador de contenido
        self.content_recommender.fit(**kwargs.get('content', {}))
        
        # Entrenar modelo de preferencias de usuario
        self._train_user_preference_model()
        
        self.is_fitted = True
        logger.info("Hybrid Recommender entrenado exitosamente")
    
    def _train_user_preference_model(self):
        """Entrenar modelo para predecir preferencias de usuario"""
        # Crear dataset de entrenamiento basado en características demográficas
        features = []
        labels = []
        
        # Simular datos de entrenamiento (en producción vendría de datos reales)
        for _, restaurant in self.restaurants_df.iterrows():
            # Características del restaurante
            rating = restaurant['rating']
            price_label = self._encode_price_label(restaurant['price_label'])
            category = self._encode_category(restaurant['Principal_category'])
            
            features.append([rating, price_label, category])
            labels.append(1 if rating >= 4.0 else 0)  # Etiqueta: bueno/no bueno
        
        # Entrenar modelo simple
        self.user_preference_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.user_preference_model.fit(features, labels)
    
    def recommend(self, user_profile: Dict, n_recommendations: int = 10) -> List[RecommendationResult]:
        """Generar recomendaciones híbridas"""
        if not self.is_fitted:
            raise ValueError("El modelo no ha sido entrenado. Llama a fit() primero.")
        
        # Obtener recomendaciones de cada modelo
        content_recs = self.content_recommender.recommend(user_profile, n_recommendations * 2)
        
        # Para collaborative filtering, usar fallback si no está entrenado
        try:
            collaborative_recs = self.collaborative_recommender.recommend(user_profile, n_recommendations * 2)
        except ValueError:
            # Si collaborative no está entrenado, usar recomendaciones populares
            collaborative_recs = self._get_popular_fallback(n_recommendations * 2)
        
        # Combinar y ponderar recomendaciones
        combined_scores = self._combine_recommendations(content_recs, collaborative_recs)
        
        # Ordenar por score combinado
        sorted_recommendations = sorted(combined_scores, key=lambda x: x.score, reverse=True)
        
        return sorted_recommendations[:n_recommendations]
    
    def _combine_recommendations(self, content_recs: List[RecommendationResult], 
                                collaborative_recs: List[RecommendationResult]) -> List[RecommendationResult]:
        """Combinar recomendaciones usando pesos"""
        combined = {}
        
        # Procesar recomendaciones de contenido
        for rec in content_recs:
            combined[rec.restaurant_id] = rec
            rec.score *= self.weights['content']
            rec.explanation += f" (Ponderación contenido: {self.weights['content']})"
        
        # Procesar recomendaciones colaborativas
        for rec in collaborative_recs:
            if rec.restaurant_id in combined:
                # Combinar scores
                combined[rec.restaurant_id].score += rec.score * self.weights['collaborative']
                combined[rec.restaurant_id].explanation += f" + Colaborativo: {self.weights['collaborative']}"
            else:
                rec.score *= self.weights['collaborative']
                rec.explanation += f" (Ponderación colaborativa: {self.weights['collaborative']})"
                combined[rec.restaurant_id] = rec
        
        return list(combined.values())
    
    def _get_popular_fallback(self, n_recommendations: int) -> List[RecommendationResult]:
        """Obtener recomendaciones populares como fallback"""
        recommendations = []
        popular_restaurants = self.restaurants_df.nlargest(n_recommendations, 'rating')
        
        for _, restaurant in popular_restaurants.iterrows():
            recommendation = RecommendationResult(
                restaurant_id=str(restaurant.get('id', len(recommendations))),
                name=restaurant['name'],
                score=float(restaurant['rating'] / 5.0),  # Normalizar a 0-1
                explanation="Popularidad y calificación alta (fallback)",
                confidence=70.0,
                category=restaurant['Principal_category'],
                price_range=restaurant['price_label']
            )
            recommendations.append(recommendation)
        
        return recommendations
    
    def _encode_price_label(self, price_label: str) -> int:
        """Codificar etiqueta de precio a número"""
        price_mapping = {
            'Precio accesible': 1,
            'Precio caro': 2,
            'Precio muy caro': 3
        }
        return price_mapping.get(price_label, 1)
    
    def _encode_category(self, category: str) -> int:
        """Codificar categoría a número (simplificado)"""
        # En producción, usar LabelEncoder entrenado
        return hash(category) % 100

class PredictiveAnalytics:
    """Clase para analytics predictivos"""
    
    def __init__(self, restaurants_df: pd.DataFrame):
        self.restaurants_df = restaurants_df
        self.demand_model = None
        self.sentiment_model = None
    
    def predict_restaurant_demand(self, restaurant_features: Dict) -> Dict[str, float]:
        """
        Predecir demanda para un restaurante basado en características
        
        Args:
            restaurant_features: Características del restaurante
            
        Returns:
            Diccionario con predicciones de demanda
        """
        # Implementación simplificada - en producción usar modelo entrenado
        base_demand = 0.5
        
        # Ajustar por calificación
        rating_boost = restaurant_features.get('rating', 3.0) / 5.0 * 0.3
        
        # Ajustar por precio
        price_factor = 1.0
        if restaurant_features.get('price_label') == 'Precio accesible':
            price_factor = 1.2
        elif restaurant_features.get('price_label') == 'Precio muy caro':
            price_factor = 0.8
        
        predicted_demand = (base_demand + rating_boost) * price_factor
        
        return {
            'predicted_demand': min(predicted_demand, 1.0),
            'confidence': 0.75,
            'factors': {
                'rating_impact': rating_boost,
                'price_impact': price_factor - 1.0
            }
        }
    
    def analyze_user_segments(self, user_data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analizar segmentos de usuarios para insights de negocio
        
        Args:
            user_data: DataFrame con datos de usuarios
            
        Returns:
            Diccionario con análisis de segmentos
        """
        segments = {}
        
        # Segmentación por estrato
        estrato_segments = user_data.groupby('estrato_socioeconomico').agg({
            'ingresos_mensuales': 'mean',
            'promedio_gasto_comida': 'mean',
            'consume_licor': lambda x: (x == 'Sí').mean()
        }).round(2)
        
        segments['by_stratum'] = estrato_segments.to_dict()
        
        # Segmentación por preferencias alimenticias
        preference_segments = user_data.groupby('preferencias_alimenticias').agg({
            'promedio_gasto_comida': 'mean',
            'frecuencia_visita': 'mean'
        }).round(2)
        
        segments['by_preferences'] = preference_segments.to_dict()
        
        # Insights clave
        segments['key_insights'] = {
            'highest_spending_stratum': estrato_segments['promedio_gasto_comida'].idxmax(),
            'most_loyal_preference': preference_segments['frecuencia_visita'].idxmax(),
            'alcohol_consumption_rate': (user_data['consume_licor'] == 'Sí').mean()
        }
        
        return segments

# Factory function
def create_recommender(recommender_type: str, restaurants_df: pd.DataFrame, **kwargs) -> BaseRecommender:
    """
    Factory para crear recomendadores
    
    Args:
        recommender_type: Tipo de recomendador ('content', 'collaborative', 'hybrid')
        restaurants_df: DataFrame de restaurantes
        **kwargs: Argumentos adicionales para el recomendador
        
    Returns:
        Instancia del recomendador solicitado
    """
    if recommender_type == 'content':
        return ContentBasedRecommender(restaurants_df)
    elif recommender_type == 'collaborative':
        return CollaborativeFilteringRecommender(restaurants_df)
    elif recommender_type == 'hybrid':
        return HybridRecommender(restaurants_df)
    else:
        raise ValueError(f"Tipo de recomendador no soportado: {recommender_type}")

if __name__ == "__main__":
    # Ejemplo de uso
    pass
