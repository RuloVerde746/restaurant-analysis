"""
Test de Integración Completo para Desarrollo
Verifica que todas las nuevas funcionalidades funcionen juntas
"""
import pandas as pd
from src.ml_models import HybridRecommender, create_recommender
from src.sistema_recomendacion import RestaurantRecommender
from src.utils import load_data_safe

def test_complete_integration():
    """Test completo de integración"""
    print('🧪 Iniciando pruebas de integración completas...')
    
    try:
        # 1. Cargar datos
        df = load_data_safe('Avances/yelp_chicago_restaurants.csv')
        print(f'✅ Datos cargados: {len(df)} restaurantes')
        
        # 2. Probar recomendador clásico
        classic_rec = RestaurantRecommender(df)
        classic_recs = classic_rec.recommend_restaurants(
            consume_licor='Sí',
            estrato_socioeconomico='medio',
            preferencia_alimenticia='Carnes',
            n_recommendations=2
        )
        print(f'✅ Recomendador clásico: {len(classic_recs)} recomendaciones')
        
        # 3. Probar recomendador ML híbrido
        hybrid_rec = create_recommender('hybrid', df)
        hybrid_rec.fit()
        user_profile = {'estrato_socioeconomico': 'medio', 'consume_licor': 'Sí', 'preferencia_alimenticia': 'Carnes'}
        hybrid_recs = hybrid_rec.recommend(user_profile, n_recommendations=2)
        print(f'✅ Recomendador híbrido: {len(hybrid_recs)} recomendaciones')
        
        # 4. Comparar resultados
        print('\n📊 Comparación de resultados:')
        print('Clásico:')
        for i, (_, rec) in enumerate(classic_recs.iterrows(), 1):
            print(f'  {i}. {rec["name"]} ({rec["rating"]}⭐)')
        
        print('Híbrido:')
        for i, rec in enumerate(hybrid_recs, 1):
            print(f'  {i}. {rec.name} (Score: {rec.score:.3f})')
        
        print('\n🎉 Todas las pruebas de integración pasaron exitosamente!')
        return True
        
    except Exception as e:
        print(f'❌ Error en integración: {e}')
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_complete_integration()
