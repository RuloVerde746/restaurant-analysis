Se recomienda para mejor visualizacion del paso a paso ir usando de un jupyter notebook en uno pero no tiene problemas si se ejecuta todo a la vez
- En el avance_EDA se muestran los datos primero en general de los 30000 datos y luego se hace el filtrado de la ciudad que se utilizo para ver las diferencias 
- El Avance_API_Yelp esta en un filtrado por partes ordenado 
- El Analisis_Avance_Final.ipynb es el mas importante por que se centra en una poblacion especifica con caracteristicas bastantes diferentes en comparacion a otras ciudades
    para un mejor entendimiendo se sugiere que se haga por partes ya que tiene una serie de preguntas en las cuales no se entenderias si se pasara por alto los datos anteriores
    
    
    "ATENCION":Para usar un dato de la media de en este caso "Chicago" 
    se recomienda Estrato esconomico entre MEDIA o ALTA, 
    calificacion entre 3 a 5 ya que no hay numero anteriores en los restaurantes que se saco la informacion 
    Preferencias alimentias: Carnes o Vegetariano ya que son mas del 50% de la poblacion en Chicago tienen esa preferencia
    Consumo de bebidas alcohólicas: SI ya que mas de un 60% de la poblacion consume alcohol segun la el EDA


El Avance_EDA.ipynb y el Avance_API_Yelp utilizan una separacion en bloques aproximada a lo siguiente:


Bloque 1: Carga y Exploración Inicial: Se carga el dataset y se realiza una primera inspección para entender sus dimensiones, tipos de datos y la presencia de valores nulos o duplicados.

Bloque 2: Limpieza y Filtrado de Datos: En esta etapa, se manejan los valores nulos, se eliminan registros duplicados y se realiza un filtrado inicial por la ciudad de interés.

Bloque 3: Análisis Descriptivo: Se calculan estadísticas básicas como la media, la moda y la mediana para entender la distribución de variables clave como la edad, los ingresos y los gastos.

Bloque 4: Tablas de Distribución: Se crean tablas de frecuencia y porcentajes para analizar la distribución de variables categóricas como el género, el estrato socioeconómico y las preferencias alimenticias.

Bloque 5: Visualización de Datos (Gráficos): Se generan gráficos como histogramas, gráficos de barras y diagramas de dispersión para identificar relaciones y tendencias entre las variables.

Bloque 6: Resumen y Exportación: Se consolida un resumen de todos los hallazgos y se exporta el dataset limpio a un archivo CSV para su uso en análisis futuros.