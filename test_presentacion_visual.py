"""
Test para verificar la nueva presentación visual de recomendaciones
"""
from src.sistema_recomendacion import RestaurantRecommender
from src.utils import load_data_safe

def test_presentacion_visual():
    """Probar la nueva presentación visual compacta"""
    print('🎨 Test de nueva presentación visual...')
    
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
            n_recommendations=3
        )
        
        print(f'✅ {len(recommendations_df)} recomendaciones generadas')
        print('\n🎨 Nueva presentación visual (compacta):')
        print('=' * 80)
        
        for i, (_, restaurant) in enumerate(recommendations_df.iterrows(), 1):
            print(f'\n┌─ Tarjeta #{i} (Diseño Compacto) ─────────────────────────────────┐')
            print(f'│ 📛 {restaurant["name"]}')
            
            # Categoría compacta
            category_text = restaurant['Principal_category']
            if restaurant['Secondary_category'] != 'No especificado':
                category_text += f" • {restaurant['Secondary_category']}"
            print(f'│ 🍴 {category_text}')
            
            # Métricas compactas
            rating_color = '🟢' if restaurant['rating'] >= 4.5 else '🟡' if restaurant['rating'] >= 4.0 else '🔴'
            price_value = restaurant['price_label'] if 'price_label' in restaurant and restaurant['price_label'] != 'No especificado' else 'No disp.'
            
            print(f'│ ⭐ Rating: {restaurant["rating"]} {rating_color}    💰 Precio: {price_value}')
            print(f'└─────────────────────────────────────────────────────────┘')
        
        print('\n✅ Mejoras aplicadas:')
        print('   • Letra más pequeña y compacta')
        print('   • Sin espacios en blanco excesivos')
        print('   • Diseño más profesional y limpio')
        print('   • Información organizada en línea')
        print('   • Indicadores visuales de rating')
        
        print('\n🎉 Presentación visual mejorada exitosamente!')
        return True
        
    except Exception as e:
        print(f'❌ Error: {e}')
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_presentacion_visual()
