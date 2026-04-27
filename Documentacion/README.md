# 📋 Guía de Ejecución del Proyecto

## 🎯 Recomendaciones de Visualización

Para una mejor comprensión del paso a paso, se recomienda ejecutar los notebooks de forma secuencial. No hay problemas si se ejecuta todo a la vez, pero la comprensión será mayor siguiendo el orden sugerido.

## 📁 Estructura de los Avances

### 📊 Avance_EDA.ipynb
- **Foco**: Análisis exploratorio de datos generales
- **Dataset**: 30,000 registros totales
- **Proceso**: Muestra datos generales primero, luego filtrado por ciudad
- **Objetivo**: Identificar diferencias y patrones entre ciudades

### 🔍 Avance_API_Yelp.ipynb  
- **Foco**: Procesamiento de datos desde API Yelp
- **Estructura**: Filtrado por partes ordenado
- **Contenido**: Datos específicos de restaurantes en Chicago

### 🎯 Analisis_Avance_Final.ipynb ⭐ *(Más Importante)*
- **Foco**: Análisis especializado en población específica
- **Características**: Perfil demográfico muy diferente a otras ciudades
- **Recomendación**: Ejecutar por partes para entender las preguntas y datos anteriores

---

## 🏙️ Perfil Específico - Chicago

### ⚠️ **ATENCIÓN**: Parámetros para Recomendaciones en Chicago

Para usar datos de referencia de **Chicago**, considere:

- **Estrato económico**: MEDIA o ALTA  
- **Calificación**: 3 a 5 estrellas (no hay calificaciones inferiores en los restaurantes analizados)
- **Preferencias alimenticias**: Carnes o Vegetariano (>50% de la población en Chicago)
- **Consumo de bebidas alcohólicas**: SÍ (>60% de la población consume alcohol según EDA)

---

## 🔄 Metodología de Análisis

### Bloque 1: Carga y Exploración Inicial
- Carga del dataset
- Inspección inicial de dimensiones
- Análisis de tipos de datos
- Detección de valores nulos y duplicados

### Bloque 2: Limpieza y Filtrado de Datos
- Manejo de valores nulos
- Eliminación de registros duplicados
- Filtrado inicial por ciudad de interés

### Bloque 3: Análisis Descriptivo
- Cálculo de estadísticas básicas (media, moda, mediana)
- Entendimiento de distribución de variables clave:
  - Edad
  - Ingresos
  - Gastos

### Bloque 4: Tablas de Distribución
- Tablas de frecuencia y porcentajes
- Análisis de variables categóricas:
  - Género
  - Estrato socioeconómico
  - Preferencias alimenticias

### Bloque 5: Visualización de Datos (Gráficos)
- Histogramas
- Gráficos de barras
- Diagramas de dispersión
- Identificación de relaciones y tendencias

### Bloque 6: Resumen y Exportación
- Consolidación de hallazgos
- Exportación de dataset limpio a CSV
- Preparación para análisis futuros

---

## 💡 Tips de Ejecución

1. **Orden Recomendado**: EDA → API Yelp → Análisis Final
2. **Entorno Virtual**: Activa el entorno virtual antes de ejecutar
3. **Dependencias**: Asegúrate de tener instaladas todas las librerías
4. **Datos**: Verifica que los archivos CSV estén en las rutas correctas

## 🔧 Solución de Problemas Comunes

### Error de Archivo No Encontrado
```python
# Verifica las rutas de los archivos
import os
print(os.getcwd())  # Directorio actual
print(os.listdir()) # Archivos en el directorio
```

### Error de Librerías Faltantes
```bash
# Instala las dependencias necesarias
pip install pandas numpy matplotlib seaborn jupyter
```

## 📞 Soporte

Si encuentras problemas durante la ejecución:
1. Revisa la sección de solución de problemas
2. Verifica las rutas de los archivos
3. Confirma que todas las dependencias estén instaladas
4. Sigue el orden recomendado de ejecución
