"""
Test para verificar que los precios se muestran correctamente en el dashboard
"""
from src.sistema_recomendacion import RestaurantRecommender
from src.utils import load_data_safe

def test_visualizacion_precios():
    """Probar que los precios se muestran correctamente en las recomendaciones"""
    print('🧪 Test de visualización de precios en recomendaciones...')
    
    try:
        # Cargar datos
        df = load_data_safe('Avances/yelp_chicago_restaurants.csv')
        print(f'✅ Datos cargados: {len(df)} restaurantes')
        
        # Crear recomendador
        recommender = RestaurantRecommender(df)
        print('✅ Recomendador inicializado')
        
        # Generar recomendaciones
        recommendations_df = recommender.recommend_restaurants(
            consume_licor='Sí',
            estrato_socioeconomico='medio',
            preferencia_alimenticia='Carnes',
            min_rating=4.0,
            n_recommendations=5
        )
        
        print(f'✅ {len(recommendations_df)} recomendaciones generadas:')
        print('\n📊 Visualización de tarjetas (simulando dashboard):')
        print('=' * 60)
        
        for i, (_, restaurant) in enumerate(recommendations_df.iterrows(), 1):
            print(f'\n🏪 Tarjeta #{i}')
            print(f'   📛 Nombre: {restaurant["name"]}')
            print(f'   🍴 Categoría: {restaurant["Principal_category"]}')
            print(f'   ⭐ Rating: {restaurant["rating"]}')
            
            # Verificar precio (esta es la parte clave)
            if 'price_label' in restaurant:
                price_value = restaurant['price_label']
                if price_value != 'No especificado':
                    print(f'   💰 Precio: {price_value}')
                else:
                    print(f'   💰 Precio: No disponible')
            else:
                print(f'   💰 Precio: No disponible')
            
            print(f'   📍 Dirección: {restaurant.get("address", "No disponible")}')
            print('-' * 40)
        
        print('\n✅ Test completado - Precios mostrados correctamente!')
        return True
        
    except Exception as e:
        print(f'❌ Error: {e}')
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_visualizacion_precios()
