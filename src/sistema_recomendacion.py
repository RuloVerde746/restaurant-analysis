"""
Sistema de Recomendación de Restaurantes
Módulo principal para recomendaciones personalizadas basadas en preferencias de usuario
"""
import pandas as pd
from typing import List, Optional, Dict, Union
from config import config


class RestaurantRecommender:
    """Clase para manejar recomendaciones de restaurantes"""
    
    def __init__(self, restaurants_df: pd.DataFrame):
        """
        Inicializar el recomendador con dataset de restaurantes
        
        Args:
            restaurants_df: DataFrame con información de restaurantes
        """
        self.restaurants_df = restaurants_df.copy()
        self._setup_categories()
    
    def _setup_categories(self) -> None:
        """Configurar diccionario de categorías por preferencia alimenticia"""
        self.categories_by_preference = {
            'Mariscos': [
                'Seafood', 'Japanese', 'Ramen', 'Asian Fusion', 'Poke', 'Somali', 
                'Hawaiian', 'Thai', 'Hainan', 'Turkish', 'Modern European', 
                'Vietnamese', 'Tapas Bars', 'Cajun/Creole', 'Southern',
                'Chinese', 'Caribbean', 'Sushi Bars', 'Fish & Chips', 
                'Cambodian', 'Laotian', 'Indonesian', 'British', 
                'Pop-Up Restaurants', 'Restaurants', 'Soul Food', 'Italian', 
                'Spanish', 'Dim Sum'
            ],
            'Pescado': [
                'Seafood', 'Japanese', 'Ramen', 'Asian Fusion', 'Poke', 'Somali', 
                'Hawaiian', 'Thai', 'HainanPan Asian', 'French', 'Modern European', 
                'Italian', 'Spanish', 'Dim Sum', 'Chinese', 'Caribbean', 
                'Sushi Bars', 'Fish & Chips', 'Cambodian', 'Laotian', 
                'Indonesian', 'British', 'Turkish', 'Australian', 'Tapas Bars', 
                'Cajun/Creole', 'Pop-Up Restaurants', 'Restaurants', 
                'Vietnamese', 'Southern'
            ],
            'Carnes': [
                'Barbeque', 'Burgers', 'Tacos', 'Tex-Mex', 'Chicken Wings', 
                'Sandwiches', 'Steakhouses', 'Argentine', 'Peruvian', 
                'Modern European', 'Tapas Bars', 'Spanish', 'Mexican', 
                'New American', 'Hainan', 'Halal', 'Greek', 'Uzbek', 'African', 
                'Australian', 'Venezuelan', 'Latin American', 'New Mexican Cuisine', 
                'Italian', 'Dim Sum', 'Pop-Up Restaurants', 'Restaurants', 
                'Soul Food', 'Southern'
            ],
            'Vegetariano': [
                'Vegetarian', 'Vegan', 'Salad', 'Falafel', 'Lebanese', 
                'Mediterranean', 'Comfort Food', 'Himalayan/Nepalese', 'Indian', 
                'Noodles', 'Italian', 'Japanese Curry', 'French', 
                'Modern European', 'Pasta Shops', 'Pizza', 'Pop-Up Restaurants', 
                'Restaurants', 'Vietnamese', 'Tapas Bars', 'Dim Sum'
            ],
            'Vegano': [
                'Vegan', 'Vegetarian', 'Salad', 'Falafel', 'Lebanese', 
                'Mediterranean', 'Himalayan/Nepalese', 'Indian', 'Japanese Curry', 
                'Italian', 'French', 'Modern European', 'Pasta Shops', 'Pizza', 
                'Pop-Up Restaurants', 'Restaurants', 'Vietnamese', 'Tapas Bars', 
                'Noodles', 'Dim Sum'
            ],
            'Otros': [
                'African', 'Bakeries', 'Caterers', 'Brasseries', 'Breakfast & Brunch', 
                'Breweries', 'Cafes', 'Coffee & Tea', 'Desserts', 'Diners', 
                'Food Court', 'Food Delivery Services', 'Hot Pot', 'Karaoke', 
                'Lounges', 'Middle Eastern', 'No especificado', 'Pancakes', 
                'Specialty Food', 'Supper Clubs', 'Venues & Event Spaces', 'Waffles'
            ]
        }
        
        self.bar_categories = [
            "Cocktail Bars", "Bars", "Wine Bars", "Beer Bar", "Beer, Wine & Spirits",
            "Whiskey Bars", "Gastropubs", "Pubs", "Brewpubs", "Halal", "Tiki Bars"
        ]
    
    def _get_categories_by_preferences(
        self, 
        consume_licor: str, 
        preferencia_alimenticia: Optional[str] = None
    ) -> List[str]:
        """
        Obtener categorías filtradas según preferencias
        
        Args:
            consume_licor: 'Sí' o 'No'
            preferencia_alimenticia: Preferencia específica de comida
            
        Returns:
            Lista de categorías filtradas
        """
        # Categorías basadas en consumo de licor
        if consume_licor.lower() == 'sí':
            categories = self.bar_categories.copy()
        else:
            all_categories = set(self.restaurants_df['Principal_category'].unique())
            categories = list(all_categories - set(self.bar_categories))
        
        # Si hay preferencia alimenticia, usar categorías específicas
        if preferencia_alimenticia and preferencia_alimenticia in self.categories_by_preference:
            categories = self.categories_by_preference[preferencia_alimenticia]
        
        return categories
    
    def _get_price_range_by_stratum(self, estrato_socioeconomico: str) -> List[str]:
        """
        Obtener rango de precios según estrato socioeconómico
        
        Args:
            estrato_socioeconomico: Estrato del usuario
            
        Returns:
            Lista de etiquetas de precio
        """
        estrato_lower = estrato_socioeconomico.lower()
        
        price_mapping = {
            'bajo': ["Precio accesible"],
            'medio': ["Precio accesible"],
            'alto': ["Precio caro"],
            'muy alto': ["Precio muy caro"]
        }
        
        return price_mapping.get(estrato_lower, list(self.restaurants_df['price_label'].unique()))
    
    def recommend_restaurants(
        self,
        consume_licor: str,
        estrato_socioeconomico: str,
        min_rating: float = 4.0,
        n_recommendations: int = 5,
        preferencia_alimenticia: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Recomendar restaurantes basados en preferencias del usuario
        
        Args:
            consume_licor: Si el usuario consume alcohol ('Sí'/'No')
            estrato_socioeconomico: Estrato socioeconómico del usuario
            min_rating: Calificación mínima deseada
            n_recommendations: Número de recomendaciones a retornar
            preferencia_alimenticia: Preferencia alimenticia específica
            
        Returns:
            DataFrame con restaurantes recomendados
        """
        # Validar inputs
        self._validate_inputs(consume_licor, estrato_socioeconomico, min_rating, preferencia_alimenticia)
        
        # Obtener categorías y rangos de precio
        categories = self._get_categories_by_preferences(consume_licor, preferencia_alimenticia)
        price_ranges = self._get_price_range_by_stratum(estrato_socioeconomico)
        
        # Filtrar restaurantes
        filtered_df = self._filter_restaurants(categories, price_ranges, min_rating)
        
        # Ordenar y retornar recomendaciones
        recommendations = self._sort_and_limit_recommendations(filtered_df, n_recommendations)
        
        # Mostrar información de categorías utilizadas
        self._show_category_info(preferencia_alimenticia, categories)
        
        return recommendations
    
    def _validate_inputs(
        self, 
        consume_licor: str, 
        estrato_socioeconomico: str, 
        min_rating: float,
        preferencia_alimenticia: Optional[str]
    ) -> None:
        """Validar los inputs de entrada"""
        valid_licor = ['sí', 'si', 'no']
        valid_stratum = ['bajo', 'medio', 'alto', 'muy alto']
        valid_preferences = list(self.categories_by_preference.keys())
        
        if consume_licor.lower() not in valid_licor:
            raise ValueError(f"consume_licor debe ser uno de {valid_licor}")
        
        if estrato_socioeconomico.lower() not in valid_stratum:
            raise ValueError(f"estrato_socioeconomico debe ser uno de {valid_stratum}")
        
        if not 1 <= min_rating <= 5:
            raise ValueError("min_rating debe estar entre 1 y 5")
        
        if preferencia_alimenticia and preferencia_alimenticia not in valid_preferences:
            raise ValueError(f"preferencia_alimenticia debe ser una de {valid_preferences}")
    
    def _filter_restaurants(
        self, 
        categories: List[str], 
        price_ranges: List[str], 
        min_rating: float
    ) -> pd.DataFrame:
        """Aplicar filtros al DataFrame de restaurantes"""
        mask = (
            (self.restaurants_df['Principal_category'].isin(categories)) |
            (self.restaurants_df['Secondary_category'].isin(categories))
        ) & (
            self.restaurants_df['rating'] >= min_rating
        ) & (
            self.restaurants_df['rating'] <= 5
        ) & (
            self.restaurants_df['price_label'].isin(price_ranges)
        ) & (
            ~self.restaurants_df['price_label'].str.lower().str.contains('no especificado|none|otro', na=False)
        )
        
        return self.restaurants_df[mask]
    
    def _sort_and_limit_recommendations(
        self, 
        filtered_df: pd.DataFrame, 
        n_recommendations: int
    ) -> pd.DataFrame:
        """Ordenar y limitar las recomendaciones"""
        return filtered_df.sort_values(
            ['rating', 'review_count'], 
            ascending=[False, False]
        ).head(n_recommendations)[
            ['name', 'Principal_category', 'Secondary_category', 'rating', 'price_label']
        ]
    
    def _show_category_info(self, preferencia_alimenticia: Optional[str], categories: List[str]) -> None:
        """Mostrar información sobre categorías utilizadas"""
        all_categories = set(self.restaurants_df['Principal_category'].unique()).union(
            set(self.restaurants_df['Secondary_category'].unique())
        )
        
        if preferencia_alimenticia:
            assigned_categories = set(cat for sublist in self.categories_by_preference.values() for cat in sublist)
            unassigned = all_categories - assigned_categories
            
            print("Categorías no entran en sus preferencias alimenticias:")
            print(sorted(unassigned))
            print("Categorias en las que se basó su búsqueda:")
            print(sorted(assigned_categories))


def interactive_recommendation_system(df: pd.DataFrame) -> None:
    """
    Sistema interactivo para recomendaciones de restaurantes
    
    Args:
        df: DataFrame con datos de restaurantes
    """
    recommender = RestaurantRecommender(df)
    
    print("=== Recomendador de Bares/Restaurantes ===")
    
    # Obtener inputs del usuario
    estrato = _get_valid_stratum()
    min_rating = _get_valid_rating()
    preferencia = _get_valid_food_preference()
    consumo = _get_valid_alcohol_consumption()
    
    # Generar recomendaciones
    recommendations = recommender.recommend_restaurants(
        consume_licor=consumo,
        estrato_socioeconomico=estrato,
        min_rating=min_rating,
        n_recommendations=5,
        preferencia_alimenticia=preferencia
    )
    
    print("\n=== Recomendaciones ===")
    print(recommendations)


def _get_valid_stratum() -> str:
    """Obtener estrato socioeconómico válido del usuario"""
    valid_options = ['bajo', 'medio', 'alto', 'muy alto']
    
    while True:
        estrato = input("¿Cuál es tu estrato socioeconómico? (bajo/medio/alto/muy alto): ").strip().lower()
        if estrato in valid_options:
            return estrato
        print(f"Opción inválida. Debe ser una de: {valid_options}")


def _get_valid_rating() -> float:
    """Obtener calificación mínima válida del usuario"""
    while True:
        try:
            rating = float(input("¿Calificación mínima del lugar? (de 1 a 5, por ejemplo 4): "))
            if 1 <= rating <= 5:
                return rating
        except ValueError:
            pass
        print("Por favor, ingresa un número entre 1 y 5.")


def _get_valid_food_preference() -> str:
    """Obtener preferencia alimenticia válida del usuario"""
    options = ['Carnes', 'Pescado', 'Mariscos', 'Vegetariano', 'Vegano', 'Otros']
    
    print("Preferencias de comida:")
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    
    while True:
        try:
            idx = int(input("Elige una opción de comida (número): "))
            if 1 <= idx <= len(options):
                return options[idx - 1]
        except ValueError:
            pass
        print(f"Opción inválida. Debe ser un número entre 1 y {len(options)}")


def _get_valid_alcohol_consumption() -> str:
    """Obtener consumo de alcohol válido del usuario"""
    while True:
        consumo = input("¿Consumes alcohol? (Sí/No): ").strip().lower()
        if consumo in ['sí', 'si', 'no']:
            return 'Sí' if consumo in ['sí', 'si'] else 'No'
        print("Responde Sí o No.")


# Función de compatibilidad para código existente
def recomendar_bares_personalizado(
    df: pd.DataFrame,
    consume_licor: str,
    estrato_socioeconomico: str,
    min_rating: float = 4.0,
    n: int = 5,
    preferencia_alimenticia: Optional[str] = None
) -> pd.DataFrame:
    """
    Función de compatibilidad para el código existente
    
    Args:
        df: DataFrame de restaurantes
        consume_licor: 'Sí' o 'No'
        estrato_socioeconomico: 'Bajo', 'Medio', 'Alto', 'Muy Alto'
        min_rating: calificación mínima
        n: número de recomendaciones
        preferencia_alimenticia: preferencia alimenticia
        
    Returns:
        DataFrame con recomendaciones
    """
    recommender = RestaurantRecommender(df)
    return recommender.recommend_restaurants(
        consume_licor=consume_licor,
        estrato_socioeconomico=estrato_socioeconomico,
        min_rating=min_rating,
        n_recommendations=n,
        preferencia_alimenticia=preferencia_alimenticia
    )


def pedir_recomendacion(df: pd.DataFrame) -> None:
    """Función de compatibilidad para el código existente"""
    interactive_recommendation_system(df)


if __name__ == "__main__":
    # Ejemplo de uso
    # df = pd.read_csv('yelp_chicago_restaurants.csv')
    # interactive_recommendation_system(df)
    pass
