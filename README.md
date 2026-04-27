# 🍽️ Análisis de Clientes y Restaurantes - Chicago

## 📊 Descripción del Proyecto

Proyecto completo de análisis de datos enfocado en el estudio de patrones de consumo de clientes y restaurantes en Chicago, Estados Unidos. Incluye desde análisis exploratorio hasta un sistema de recomendación personalizado basado en características demográficas y preferencias alimenticias.

## 🎯 Objetivos

- Analizar patrones de consumo de restaurantes en Chicago
- Identificar correlaciones entre perfil socioeconómico y hábitos alimenticios
- Desarrollar un sistema de recomendación personalizado
- Proporcionar insights para decisiones de negocio en el sector restaurantero

## 📂 Estructura del Proyecto

```
├── README.md                          # Documentación principal
├── Documentacion/                     # Documentación detallada
│   ├── README.md                      # Guía de ejecución
│   └── recomendaciones.md             # Hallazgos y conclusiones
├── Avances/                           # Análisis desarrollados
│   ├── Analisis_Avance_Final.ipynb    # Análisis principal + sistema recomendación
│   ├── Avance_API_Yelp.ipynb          # Procesamiento API Yelp
│   └── Avance_EDA.ipynb               # Análisis exploratorio de datos
├── Datos/                             # Conjuntos de datos
│   ├── base_datos_restaurantes_USA_v2.csv
│   ├── clientes_chicago.csv
│   └── yelp_chicago_restaurants.csv
├── requirements.txt                   # Dependencias del proyecto
├── .env.example                       # Variables de entorno ejemplo
└── .gitignore                         # Archivos ignorados por Git
```

## 🛠️ Tecnologías Utilizadas

- **Python 3.8+**
- **Pandas** - Manipulación y análisis de datos
- **NumPy** - Cálculos numéricos
- **Matplotlib** - Visualización de datos
- **Seaborn** - Visualizaciones estadísticas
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
