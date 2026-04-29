"""
Test del Sistema Simplificado - Solo Recomendador Clásico
"""
from src.sistema_recomendacion import RestaurantRecommender
from src.utils import load_data_safe

def test_sistema_simplificado():
    """Probar el sistema simplificado con solo el recomendador clásico"""
    print('Probando sistema simplificado (solo recomendador clásico)...')
    
    try:
        # Cargar datos
        df = load_data_safe('Avances/yelp_chicago_restaurants.csv')
        print(f'Datos cargados: {len(df)} restaurantes')
        
        # Crear recomendador clásico
        recommender = RestaurantRecommender(df)
        print('Recomendador clásico inicializado')
        
        # Probar recomendación
        recommendations_df = recommender.recommend_restaurants(
            consume_licor='Sí',
            estrato_socioeconomico='medio',
            preferencia_alimenticia='Carnes',
            min_rating=4.0,
            n_recommendations=3
        )
        
        print(f'{len(recommendations_df)} recomendaciones generadas:')
        for i, (_, restaurant) in enumerate(recommendations_df.iterrows(), 1):
            print(f'   {i}. {restaurant["name"]} ({restaurant["rating"]} estrellas) - {restaurant["price_label"]}')
        
        print('Sistema simplificado funcionando perfectamente!')
        return True
        
    except Exception as e:
        print(f'Error: {e}')
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_sistema_simplificado()
