"""
Tests Automatizados para Sistema de Recomendación
Suite de pruebas unitarias y de integración con pytest
"""
import pytest
import pandas as pd
import numpy as np
from unittest.mock import Mock, patch
import sys
import os

# Agregar rutas del proyecto
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.sistema_recomendacion import RestaurantRecommender, recomendar_bares_personalizado
from src.ml_models import ContentBasedRecommender, HybridRecommender, create_recommender
from src.utils import load_data_safe, validate_data_quality, clean_data_basic

# Fixtures para datos de prueba
@pytest.fixture
def sample_restaurants_df():
    """Fixture con datos de prueba de restaurantes"""
    return pd.DataFrame({
        'name': ['Restaurant A', 'Restaurant B', 'Restaurant C', 'Restaurant D'],
        'rating': [4.5, 3.8, 4.2, 4.7],
        'price_label': ['Precio accesible', 'Precio caro', 'Precio accesible', 'Precio muy caro'],
        'Principal_category': ['Italian', 'Mexican', 'Japanese', 'American'],
        'Secondary_category': ['Pasta', 'Tacos', 'Sushi', 'Burgers'],
        'review_count': [150, 80, 200, 120],
        'address': ['123 Main St', '456 Oak Ave', '789 Pine Rd', '321 Elm St'],
        'coordinates': ['41.8781,-87.6298', '41.9031,-87.6239', '41.8689,-87.6053', '41.9280,-87.6330']
    })

@pytest.fixture
def sample_user_profile():
    """Fixture con perfil de usuario de prueba"""
    return {
        'estrato_socioeconomico': 'medio',
        'consume_licor': 'Sí',
        'preferencia_alimenticia': 'Carnes',
        'min_rating': 4.0
    }

class TestRestaurantRecommender:
    """Tests para la clase RestaurantRecommender"""
    
    def test_init(self, sample_restaurants_df):
        """Probar inicialización del recomendador"""
        recommender = RestaurantRecommender(sample_restaurants_df)
        
        assert recommender.restaurants_df is not None
        assert len(recommender.restaurants_df) == 4
        assert recommender.categories_by_preference is not None
        assert 'Carnes' in recommender.categories_by_preference
        assert 'Mariscos' in recommender.categories_by_preference
    
    def test_recommend_restaurants_basic(self, sample_restaurants_df, sample_user_profile):
        """Probar recomendación básica"""
        recommender = RestaurantRecommender(sample_restaurants_df)
        
        recommendations = recommender.recommend_restaurants(
            consume_licor=sample_user_profile['consume_licor'],
            estrato_socioeconomico=sample_user_profile['estrato_socioeconomico'],
            min_rating=sample_user_profile['min_rating'],
            n_recommendations=2,
            preferencia_alimenticia=sample_user_profile['preferencia_alimenticia']
        )
        
        assert isinstance(recommendations, pd.DataFrame)
        assert len(recommendations) <= 2
        assert 'name' in recommendations.columns
        assert 'rating' in recommendations.columns
        assert 'price_label' in recommendations.columns
        
        # Verificar que todas las recomendaciones cumplen el rating mínimo
        assert all(recommendations['rating'] >= sample_user_profile['min_rating'])
    
    def test_recommend_restaurants_no_preferences(self, sample_restaurants_df, sample_user_profile):
        """Probar recomendación sin preferencias alimenticias"""
        recommender = RestaurantRecommender(sample_restaurants_df)
        
        recommendations = recommender.recommend_restaurants(
            consume_licor=sample_user_profile['consume_licor'],
            estrato_socioeconomico=sample_user_profile['estrato_socioeconomico'],
            min_rating=sample_user_profile['min_rating'],
            n_recommendations=3
            # Sin preferencia_alimenticia
        )
        
        assert isinstance(recommendations, pd.DataFrame)
        assert len(recommendations) <= 3
    
    def test_validate_inputs(self, sample_restaurants_df):
        """Probar validación de inputs"""
        recommender = RestaurantRecommender(sample_restaurants_df)
        
        # Test estrato inválido
        with pytest.raises(ValueError, match="estrato_socioeconomico debe ser uno de"):
            recommender.recommend_restaurants(
                consume_licor='Sí',
                estrato_socioeconomico='invalido',
                min_rating=4.0
            )
        
        # Test rating inválido
        with pytest.raises(ValueError, match="min_rating debe estar entre 1 y 5"):
            recommender.recommend_restaurants(
                consume_licor='Sí',
                estrato_socioeconomico='medio',
                min_rating=6.0
            )
        
        # Test preferencia inválida
        with pytest.raises(ValueError, match="preferencia_alimenticia debe ser una de"):
            recommender.recommend_restaurants(
                consume_licor='Sí',
                estrato_socioeconomico='medio',
                min_rating=4.0,
                preferencia_alimenticia='Invalida'
            )

class TestMLModels:
    """Tests para modelos de Machine Learning"""
    
    def test_content_based_recommender_init(self, sample_restaurants_df):
        """Probar inicialización de ContentBasedRecommender"""
        recommender = ContentBasedRecommender(sample_restaurants_df)
        
        assert recommender.restaurants_df is not None
        assert not recommender.is_fitted
        assert recommender.vectorizer is None
        assert recommender.feature_matrix is None
    
    def test_content_based_recommender_fit(self, sample_restaurants_df):
        """Probar entrenamiento de ContentBasedRecommender"""
        recommender = ContentBasedRecommender(sample_restaurants_df)
        
        # Usar parámetros más permisivos para datos pequeños
        recommender.fit(text_features=['Principal_category'], numerical_features=['rating'])
        
        assert recommender.is_fitted
        assert recommender.vectorizer is not None
        assert recommender.feature_matrix is not None
        assert recommender.feature_matrix.shape[0] == len(sample_restaurants_df)
    
    def test_content_based_recommender_recommend(self, sample_restaurants_df, sample_user_profile):
        """Probar recomendaciones de ContentBasedRecommender"""
        recommender = ContentBasedRecommender(sample_restaurants_df)
        recommender.fit(text_features=['Principal_category'], numerical_features=['rating'])
        
        recommendations = recommender.recommend(sample_user_profile, n_recommendations=2)
        
        assert isinstance(recommendations, list)
        assert len(recommendations) <= 2
        
        # Verificar estructura de recomendaciones
        if recommendations:
            rec = recommendations[0]
            assert hasattr(rec, 'restaurant_id')
            assert hasattr(rec, 'name')
            assert hasattr(rec, 'score')
            assert hasattr(rec, 'explanation')
            assert hasattr(rec, 'confidence')
    
    def test_hybrid_recommender_init(self, sample_restaurants_df):
        """Probar inicialización de HybridRecommender"""
        recommender = HybridRecommender(sample_restaurants_df)
        
        assert recommender.content_recommender is not None
        assert recommender.collaborative_recommender is not None
        assert not recommender.is_fitted
    
    def test_create_recommender_factory(self, sample_restaurants_df):
        """Probar factory function para crear recomendadores"""
        # Test content recommender
        content_rec = create_recommender('content', sample_restaurants_df)
        assert isinstance(content_rec, ContentBasedRecommender)
        
        # Test hybrid recommender
        hybrid_rec = create_recommender('hybrid', sample_restaurants_df)
        assert isinstance(hybrid_rec, HybridRecommender)
        
        # Test invalid type
        with pytest.raises(ValueError, match="Tipo de recomendador no soportado"):
            create_recommender('invalid', sample_restaurants_df)

class TestUtils:
    """Tests para funciones de utilidad"""
    
    def test_validate_data_quality(self, sample_restaurants_df):
        """Probar función de validación de calidad de datos"""
        quality = validate_data_quality(sample_restaurants_df)
        
        assert 'total_rows' in quality
        assert 'total_columns' in quality
        assert 'duplicate_rows' in quality
        assert 'null_values' in quality
        assert 'column_quality' in quality
        
        assert quality['total_rows'] == 4
        assert quality['total_columns'] == len(sample_restaurants_df.columns)
    
    def test_clean_data_basic(self, sample_restaurants_df):
        """Probar función de limpieza básica"""
        # Añadir datos duplicados
        df_with_duplicates = pd.concat([sample_restaurants_df, sample_restaurants_df.iloc[:2]])
        
        cleaned_df = clean_data_basic(df_with_duplicates)
        
        # Verificar que se eliminaron duplicados
        assert len(cleaned_df) < len(df_with_duplicates)
        assert len(cleaned_df) == len(sample_restaurants_df)
    
    def test_load_data_safe_file_not_found(self):
        """Probar manejo de error cuando archivo no existe"""
        with pytest.raises(FileNotFoundError, match="Archivo no encontrado"):
            load_data_safe('nonexistent_file.csv')
    
    @patch('pandas.read_csv')
    def test_load_data_safe_success(self, mock_read_csv, sample_restaurants_df):
        """Probar carga exitosa de datos"""
        mock_read_csv.return_value = sample_restaurants_df
        
        with patch('os.path.exists', return_value=True):
            result = load_data_safe('test_file.csv')
            
            assert result is not None
            assert len(result) == len(sample_restaurants_df)
            mock_read_csv.assert_called_once()

class TestIntegration:
    """Tests de integración"""
    
    def test_recomendar_bares_personalizado_function(self, sample_restaurants_df, sample_user_profile):
        """Probar función de compatibilidad recomendar_bares_personalizado"""
        recommendations = recomendar_bares_personalizado(
            df=sample_restaurants_df,
            consume_licor=sample_user_profile['consume_licor'],
            estrato_socioeconomico=sample_user_profile['estrato_socioeconomico'],
            min_rating=sample_user_profile['min_rating'],
            n=2,
            preferencia_alimenticia=sample_user_profile['preferencia_alimenticia']
        )
        
        assert isinstance(recommendations, pd.DataFrame)
        assert len(recommendations) <= 2
        assert 'name' in recommendations.columns
    
    def test_end_to_end_workflow(self, sample_restaurants_df, sample_user_profile):
        """Probar flujo completo de recomendación"""
        # 1. Validar datos
        quality = validate_data_quality(sample_restaurants_df)
        assert quality['total_rows'] > 0
        
        # 2. Limpiar datos
        cleaned_df = clean_data_basic(sample_restaurants_df)
        assert len(cleaned_df) > 0
        
        # 3. Crear recomendador
        recommender = RestaurantRecommender(cleaned_df)
        
        # 4. Generar recomendaciones
        recommendations = recommender.recommend_restaurants(
            consume_licor=sample_user_profile['consume_licor'],
            estrato_socioeconomico=sample_user_profile['estrato_socioeconomico'],
            min_rating=sample_user_profile['min_rating'],
            n_recommendations=3,
            preferencia_alimenticia=sample_user_profile['preferencia_alimenticia']
        )
        
        # 5. Validar resultados
        assert isinstance(recommendations, pd.DataFrame)
        assert len(recommendations) <= 3
        assert all(recommendations['rating'] >= sample_user_profile['min_rating'])

class TestErrorHandling:
    """Tests para manejo de errores y casos edge"""
    
    def test_empty_dataframe(self):
        """Probar manejo de DataFrame vacío"""
        empty_df = pd.DataFrame()
        
        with pytest.raises(ValueError):
            RestaurantRecommender(empty_df)
    
    def test_no_valid_recommendations(self, sample_restaurants_df):
        """Probar caso donde no hay recomendaciones válidas"""
        recommender = RestaurantRecommender(sample_restaurants_df)
        
        # Solicitar rating muy alto que no existe en los datos
        recommendations = recommender.recommend_restaurants(
            consume_licor='Sí',
            estrato_socioeconomico='medio',
            min_rating=5.0,  # Rating máximo que no existe
            n_recommendations=5
        )
        
        # Debería retornar DataFrame vacío o con muy pocos resultados
        assert isinstance(recommendations, pd.DataFrame)
        assert len(recommendations) == 0
    
    def test_invalid_user_preferences(self, sample_restaurants_df):
        """Probar preferencias de usuario inválidas"""
        recommender = RestaurantRecommender(sample_restaurants_df)
        
        # Test con datos faltantes
        with pytest.raises(ValueError):
            recommender.recommend_restaurants(
                consume_licor='',
                estrato_socioeconomico='',
                min_rating=4.0
            )

# Tests de rendimiento (opcionales)
class TestPerformance:
    """Tests para evaluar rendimiento"""
    
    def test_large_dataset_performance(self):
        """Probar rendimiento con dataset más grande"""
        # Crear dataset sintético más grande
        large_df = pd.DataFrame({
            'name': [f'Restaurant {i}' for i in range(1000)],
            'rating': np.random.uniform(3.0, 5.0, 1000),
            'price_label': np.random.choice(['Precio accesible', 'Precio caro', 'Precio muy caro'], 1000),
            'Principal_category': np.random.choice(['Italian', 'Mexican', 'Japanese', 'American'], 1000),
            'Secondary_category': ['No especificado'] * 1000,
            'review_count': np.random.randint(10, 500, 1000)
        })
        
        recommender = RestaurantRecommender(large_df)
        
        import time
        start_time = time.time()
        
        recommendations = recommender.recommend_restaurants(
            consume_licor='Sí',
            estrato_socioeconomico='medio',
            min_rating=4.0,
            n_recommendations=10
        )
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        # El procesamiento debería tomar menos de 1 segundo
        assert processing_time < 1.0
        assert isinstance(recommendations, pd.DataFrame)

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
