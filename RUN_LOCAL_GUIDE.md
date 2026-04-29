# 🚀 Guía de Ejecución Local - Rama Development

## 📋 Requisitos Previos

### **Python y Sistema**
- Python 3.9+ (recomendado 3.11)
- Git instalado
- Terminal/PowerShell

### **Archivos Necesarios**
- Asegúrate de estar en la rama `development`
- Archivos de datos en `Avances/` deben existir

---

## 🛠️ Paso 1: Instalación de Dependencias

### **Instalar dependencias principales**
```bash
pip install -r requirements.txt
```

### **Instalar dependencias de API**
```bash
pip install -r api/requirements.txt
```

### **Instalar dependencias de Dashboard**
```bash
pip install -r dashboard/requirements.txt
```

### **Instalar dependencias de testing**
```bash
pip install pytest pytest-cov pytest-asyncio
```

### **Instalación completa (todo en uno)**
```bash
pip install -r requirements.txt
pip install -r api/requirements.txt  
pip install -r dashboard/requirements.txt
pip install pytest pytest-cov pytest-asyncio
```

---

## 🧪 Paso 2: Verificar Instalación

### **Test de importaciones básicas**
```bash
python -c "
import sys
sys.path.append('.')
from src.sistema_recomendacion import RestaurantRecommender
from src.ml_models import create_recommender
from src.utils import load_data_safe
print('✅ Importaciones básicas funcionando')
"
```

### **Test de importaciones API**
```bash
python -c "
from api.main import app, RecommendationRequest
print('✅ API FastAPI importada correctamente')
"
```

---

## 🌐 Paso 3: Probar API FastAPI

### **Iniciar el servidor API**
```bash
cd api
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### **Verificar que funciona**
1. Abre tu navegador y ve a: http://localhost:8000
2. Deberías ver: `{"message": "Restaurant Recommendation API v2.0.0"...}`
3. Ve a la documentación: http://localhost:8000/docs
4. Explora los endpoints disponibles

### **Probar endpoints manualmente**
```bash
# Health check
curl http://localhost:8000/health

# Obtener analytics
curl http://localhost:8000/analytics

# Obtener categorías
curl http://localhost:8000/categories
```

---

## 📊 Paso 4: Probar Dashboard Streamlit

### **Iniciar el dashboard**
```bash
cd dashboard
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

### **Verificar que funciona**
1. Abre tu navegador y ve a: http://localhost:8501
2. Deberías ver el dashboard con:
   - Panel de control principal
   - Métricas de restaurantes y clientes
   - Gráficos interactivos
3. Prueba las diferentes pestañas:
   - 🏠 Inicio
   - 🎯 Recomendaciones
   - 📊 Análisis
   - 🔍 Explorar Datos
   - ⚙️ Configuración

---

## 🧪 Paso 5: Ejecutar Tests Automatizados

### **Ejecutar todos los tests**
```bash
pytest tests/ -v --cov=src
```

### **Ejecutar tests específicos**
```bash
# Tests de recomendador clásico
pytest tests/test_recommender.py::TestRestaurantRecommender -v

# Tests de modelos ML
pytest tests/test_recommender.py::TestMLModels -v

# Tests de integración
pytest tests/test_recommender.py::TestIntegration -v
```

### **Verificar coverage**
```bash
pytest tests/ --cov=src --cov-report=html
# Abre htmlcov/index.html para ver el reporte detallado
```

---

## 🔍 Paso 6: Probar Integración Completa

### **Ejecutar test de integración**
```bash
python test_integration.py
```

### **Salida esperada**
```
🧪 Iniciando pruebas de integración completas...
✅ Datos cargados: 200 restaurantes
✅ Recomendador clásico: 2 recomendaciones
✅ Recomendador híbrido: 2 recomendaciones

📊 Comparación de resultados:
Clásico:
  1. XOchimilco Mexican Restaurant (4.8⭐)
  2. Aloha Wagon (4.8⭐)
Híbrido:
  1. Girl & The Goat (Score: 0.591)
  2. Wildberry Pancakes and Cafe (Score: 0.591)

🎉 Todas las pruebas de integración pasaron exitosamente!
```

---

## 🎯 Paso 7: Probar Sistema de Recomendación

### **Probar recomendador clásico**
```bash
python -c "
from src.sistema_recomendacion import RestaurantRecommender
from src.utils import load_data_safe

df = load_data_safe('Avances/yelp_chicago_restaurants.csv')
recommender = RestaurantRecommender(df)

recommendations = recommender.recommend_restaurants(
    consume_licor='Sí',
    estrato_socioeconomico='medio',
    preferencia_alimenticia='Carnes',
    n_recommendations=3
)

print('Recomendaciones clásicas:')
for i, (_, rec) in enumerate(recommendations.iterrows(), 1):
    print(f'{i}. {rec[\"name\"]} ({rec[\"rating\"]}⭐) - {rec[\"price_label\"]}')
"
```

### **Probar recomendador ML híbrido**
```bash
python -c "
from src.ml_models import create_recommender
from src.utils import load_data_safe

df = load_data_safe('Avances/yelp_chicago_restaurants.csv')
recommender = create_recommender('hybrid', df)
recommender.fit()

user_profile = {
    'estrato_socioeconomico': 'medio',
    'consume_licor': 'Sí',
    'preferencia_alimenticia': 'Carnes'
}

recommendations = recommender.recommend(user_profile, n_recommendations=3)
print('Recomendaciones híbridas:')
for i, rec in enumerate(recommendations, 1):
    print(f'{i}. {rec.name} (Score: {rec.score:.3f}) - {rec.explanation}')
"
```

---

## 🐳 Paso 8: Probar Docker (Opcional)

### **Construir y ejecutar con Docker**
```bash
cd docker
docker-compose up -d
```

### **Verificar servicios**
- API: http://localhost:8000
- Dashboard: http://localhost:8501
- Redis: localhost:6379

### **Detener servicios**
```bash
docker-compose down
```

---

## 🔧 Troubleshooting

### **Problemas Comunes**

#### **Error: ModuleNotFoundError**
```bash
# Asegúrate de estar en el directorio raíz del proyecto
cd c:\Users\RuVe7\Desktop\ProyectoM1_MatiasGutierrez
python -c "import sys; print(sys.path)"
```

#### **Error: FileNotFoundError**
```bash
# Verifica que los archivos de datos existan
ls Avances/
# Deberías ver: yelp_chicago_restaurants.csv, clientes_chicago.csv
```

#### **Error: Puerto ocupado**
```bash
# Cambiar el puerto
uvicorn main:app --port 8001
# o
streamlit run app.py --server.port 8502
```

#### **Error: Dependencias faltantes**
```bash
# Instalar todo desde cero
pip install --upgrade pip
pip install -r requirements.txt
pip install -r api/requirements.txt
pip install -r dashboard/requirements.txt
```

---

## ✅ Checklist de Verificación

Antes de hacer merge a main, verifica:

- [ ] **API**: http://localhost:8000 responde correctamente
- [ ] **Dashboard**: http://localhost:8501 carga todas las pestañas
- [ ] **Tests**: `pytest tests/ -v` pasa todos los tests
- [ ] **Integración**: `python test_integration.py` funciona
- [ ] **Recomendaciones**: Ambos algoritmos generan resultados
- [ ] **Documentación**: http://localhost:8000/docs es accesible
- [ ] **Performance**: Respuesta <200ms en endpoints principales

---

## 🚀 Comandos Rápidos

### **Todo en una terminal**
```bash
# Terminal 1 - API
cd api && uvicorn main:app --reload --port 8000

# Terminal 2 - Dashboard  
cd dashboard && streamlit run app.py --server.port 8501

# Terminal 3 - Tests
pytest tests/ -v --cov=src

# Terminal 4 - Integración
python test_integration.py
```

---

## 📞 Soporte

Si encuentras problemas:

1. **Revisa los logs** de cada servicio
2. **Verifica las dependencias** con `pip list`
3. **Confirma la rama** con `git branch`
4. **Reinicia los servicios** si es necesario

---

## 🎉 ¡Listo para Merge!

Una vez que todos los pasos anteriores funcionen correctamente:

1. **Haz commit de cambios** si es necesario
2. **Cambia a main**: `git checkout main`
3. **Hace merge**: `git merge development`
4. **Sube a GitHub**: `git push origin main`

¡Tu proyecto estará listo para producción! 🚀
