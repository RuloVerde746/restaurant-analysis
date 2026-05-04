# 🍽️ Restaurant Recommendation System - Chicago

## 📊 Descripción del Proyecto

Sistema completo de recomendación de restaurantes para Chicago con API REST, dashboard interactivo y contenerización Docker. Incluye análisis de datos y sistema de recomendación personalizado basado en preferencias alimenticias y perfil socioeconómico.

## 🚀 Características Principales

- **API REST** con FastAPI para recomendaciones personalizadas
- **Dashboard interactivo** con Streamlit para exploración visual
- **Sistema de recomendación** basado en reglas de negocio funcionales
- **Docker completo** para despliegue en producción
- **Datos reales** de restaurantes de Chicago (Yelp API)

## 🎯 Funcionalidades

- Recomendaciones personalizadas según estrato y preferencias
- Filtrado por rating y categorías alimenticias
- Visualización interactiva de datos y resultados
- API RESTful con 5 endpoints funcionales
- Despliegue listo para producción con Docker

## 📂 Estructura del Proyecto

```
├── README.md                          # Documentación principal
├── api/                               # API REST FastAPI
│   ├── main.py                        # Endpoints y lógica
│   └── requirements.txt              # Dependencias API
├── dashboard/                         # Dashboard Streamlit
│   ├── app.py                         # Interfaz web
│   └── requirements.txt              # Dependencias dashboard
├── docker/                            # Configuración Docker
│   ├── Dockerfile                     # Multi-stage build
│   └── docker-compose.yml            # 4 servicios orquestados
├── src/                               # Sistema de recomendación
│   ├── sistema_recomendacion.py       # Lógica principal
│   ├── ml_models.py                   # Modelos ML (simplificado)
│   └── utils.py                       # Utilidades
├── tests/                             # Tests automatizados
│   └── test_recommender.py            # Tests unitarios
├── Avances/                           # Datos de restaurantes
│   ├── yelp_chicago_restaurants.csv   # Datos principales
│   └── clientes_chicago.csv           # Datos de clientes
├── requirements.txt                   # Dependencias generales
└── .env.example                       # Variables de entorno
└── .gitignore                         # Archivos ignorados por Git
```

## � Ejecución Rápida

### **Opción 1: Ejecución Local**

#### **1. Instalar Dependencias**
```bash
pip install -r requirements.txt
pip install -r api/requirements.txt
pip install -r dashboard/requirements.txt
```

#### **2. Iniciar API**
```bash
cd api
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
**Acceso:** http://localhost:8000/docs

#### **3. Iniciar Dashboard**
```bash
cd dashboard
streamlit run app.py --server.port 8501
```
**Acceso:** http://localhost:8501

### **Opción 2: Docker (Producción)**

#### **1. Construir y Ejecutar**
```bash
cd docker
docker-compose build
docker-compose up -d
```

#### **2. Verificar Servicios**
```bash
docker-compose ps
# API: http://localhost:8000
# Dashboard: http://localhost:8501
# Nginx: http://localhost:80
```

## 🧪 Probar API

### **Ejemplo de Uso**
```bash
# PowerShell (Windows)
$headers = @{
    "Content-Type" = "application/json"
}
$body = @{
    user_profile = @{
        estrato_socioeconomico = "medio"
        consume_licor = "Sí"
        preferencia_alimenticia = "Carnes"
    }
    min_rating = 4.0
    n_recommendations = 3
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri "http://localhost:8000/recommendations" -Method POST -Headers $headers -Body $body
$response.Content
```

### **Respuesta Esperada**
```json
{
  "recommendations": [
    {
      "name": "No Vacancy",
      "rating": 4.6,
      "price_label": "Precio accesible",
      "principal_category": "New American"
    }
  ],
  "total_count": 3,
  "processing_time_ms": 150
}
```

## 🛠️ Tecnologías Utilizadas

- **Python 3.11+**
- **FastAPI** - API REST
- **Streamlit** - Dashboard web
- **Docker** - Contenerización
- **Pandas** - Manipulación de datos
- **NumPy** - Cálculos numéricos
- **Jupyter Notebook** - Análisis interactivo

## 🚀 Configuración del Entorno

### Prerrequisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación

1. Clonar el repositorio:
```bash
git clone <URL_DEL_REPOSITORIO>
cd ProyectoM1_MatiasGutierrez
```

2. Crear entorno virtual (recomendado):
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate     # Windows
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Configurar variables de entorno:
```bash
cp .env.example .env
# Editar .env con tus claves API
```

## 📋 Metodología de Análisis

El proyecto sigue una estructura metodológica de 6 bloques:

1. **Carga y Exploración Inicial**: Inspección de datos y estructura
2. **Limpieza y Filtrado**: Manejo de valores nulos y duplicados
3. **Análisis Descriptivo**: Estadísticas básicas y distribuciones
4. **Tablas de Distribución**: Análisis de variables categóricas
5. **Visualización de Datos**: Gráficos para identificar patrones
6. **Resumen y Exportación**: Consolidación de hallazgos

## 🔍 Hallazgos Principales

### Segmentación por Ciudad
- Los patrones de consumo varían significativamente entre ciudades
- Chicago muestra un perfil socioeconómico medio-alto distintivo

### Relaciones Clave
- **Correlación directa** entre ingresos mensuales y gasto en comida
- **Consumidores de licor**: Presentan ingresos más altos y mayor gasto promedio
- **Preferencias alimenticias**: Varían geográficamente, con predominio de carnes y opciones vegetarianas en Chicago

### Perfil Target - Chicago
- **Estrato**: Medio o Alto
- **Calificación preferida**: 3-5 estrellas
- **Preferencias**: Carnes o Vegetariano (>50% población)
- **Consumo alcohol**: Sí (>60% población)

## 🤖 Sistema de Recomendación

El proyecto incluye un sistema interactivo que recomienda restaurantes basado en:

- Estrato socioeconómico
- Preferencias alimenticias (Carnes, Pescado, Mariscos, Vegetariano, Vegano)
- Consumo de alcohol
- Calificación mínima deseada
- Rango de precios

### Uso del Sistema

```python
# Importar el sistema de recomendación
from Avances.sistema_recomendacion import pedir_recomendacion

# Ejecutar recomendación interactiva
pedir_recomendacion(df_yelp)
```

## 📊 Visualizaciones Destacadas

- Distribución de consumo de licor por estrato socioeconómico
- Categorías de restaurantes más populares en Chicago
- Correlación entre ingresos y gasto en comida
- Análisis de preferencias alimenticias por demographics

## 🔐 Seguridad y Buenas Prácticas

- **Variables de entorno** para claves API y datos sensibles
- **Git ignore** configurado para excluir archivos sensibles
- **Código modular** con funciones reutilizables
- **Documentación completa** en notebooks y código

## 📈 Métricas y Resultados

- **Dataset analizado**: 30,000 registros de clientes
- **Restaurantes evaluados**: 200+ establecimientos en Chicago
- **Precisión del sistema**: Basado en filtrado colaborativo y contenido
- **Cobertura de categorías**: 65+ tipos de cocina mapeados

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crear una feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit los cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la branch (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 📞 Contacto

**Matías Gutiérrez** - Análisis de Datos  
- Proyecto desarrollado como parte del Módulo 1 de análisis de datos

## 🙏 Agradecimientos

- Datos proporcionados por Yelp API
- Dataset sintético de clientes de restaurantes en EE.UU.
- Bibliotecas de visualización y análisis de Python

---

**Nota**: Este proyecto es para fines educativos y demostrativos. Los datos han sido anonimizados para proteger la privacidad de los clientes.
