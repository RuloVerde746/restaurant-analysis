"""
Dashboard Interactivo para Sistema de Recomendación de Restaurantes
Desarrollado con Streamlit para visualización y análisis en tiempo real
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
import matplotlib.pyplot as plt
from typing import List, Dict, Any
import sys
import os

# Agregar rutas del proyecto
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# Importaciones del proyecto
from src.sistema_recomendacion import RestaurantRecommender, interactive_recommendation_system
from src.ml_models import HybridRecommender, create_recommender
from src.utils import load_data_safe, validate_data_quality, plot_distribution, plot_correlation_matrix
from config import config

# Configuración de la página
st.set_page_config(
    page_title="Restaurant Recommendation Dashboard",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .recommendation-card {
        background-color: #f8f9fa;
        padding: 0.8rem;
        border-radius: 8px;
        margin: 0.3rem 0;
        border-left: 4px solid #1f77b4;
        border: 1px solid #e9ecef;
    }
    .recommendation-card h3 {
        font-size: 1.1rem !important;
        margin: 0.2rem 0 !important;
        font-weight: 600 !important;
        color: #2c3e50 !important;
    }
    .recommendation-card p {
        font-size: 0.9rem !important;
        margin: 0.1rem 0 !important;
        color: #495057 !important;
    }
    .stMetric {
        background-color: #ffffff !important;
        border: 1px solid #dee2e6 !important;
        padding: 0.5rem !important;
        border-radius: 6px !important;
        margin: 0.2rem 0 !important;
    }
    .stMetric label {
        font-size: 0.8rem !important;
        color: #6c757d !important;
    }
    .stMetric div {
        font-size: 1rem !important;
        font-weight: 600 !important;
    }
    div[data-testid="stVerticalBlock"] > div[style*="flex-direction: column"] > div > div > div {
        padding: 0.2rem 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Estado global de la sesión
@st.cache_resource
def load_data():
    """Cargar y cachear datos"""
    try:
        restaurants_path = os.path.join(project_root, 'Avances', 'yelp_chicago_restaurants.csv')
        customers_path = os.path.join(project_root, 'Avances', 'clientes_chicago.csv')
        restaurants_df = load_data_safe(restaurants_path)
        customers_df = load_data_safe(customers_path)
        return restaurants_df, customers_df
    except Exception as e:
        st.error(f"Error cargando datos: {e}")
        return None, None

@st.cache_resource
def initialize_recommenders(restaurants_df):
    """Inicializar y cachear recomendadores (solo clásico)"""
    try:
        # Solo el recomendador clásico (confiable y probado)
        classic_recommender = RestaurantRecommender(restaurants_df)
        
        return classic_recommender, None
    except Exception as e:
        st.error(f"Error inicializando recomendadores: {e}")
        return None, None

def main():
    """Función principal del dashboard"""
    
    # Título principal
    st.markdown('<h1 class="main-header">Restaurant Recommendation Dashboard</h1>', unsafe_allow_html=True)
    
    # Cargar datos
    restaurants_df, customers_df = load_data()
    
    if restaurants_df is None or customers_df is None:
        st.error("No se pudieron cargar los datos. Por favor verifica los archivos.")
        return
    
    # Inicializar recomendadores (solo clásico)
    classic_recommender, _ = initialize_recommenders(restaurants_df)
    
    # Sidebar para navegación
    st.sidebar.title("Navegación")
    page = st.sidebar.selectbox(
        "Selecciona una página:",
        ["Inicio", "Recomendaciones", "Análisis", "Explorar Datos", "Configuración"]
    )
    
    # Mostrar contenido según página seleccionada
    if page == "Inicio":
        show_home_page(restaurants_df, customers_df)
    elif page == "Recomendaciones":
        show_recommendations_page(classic_recommender, customers_df)
    elif page == "Análisis":
        show_analysis_page(restaurants_df, customers_df)
    elif page == "Explorar Datos":
        show_data_exploration_page(restaurants_df, customers_df)
    elif page == "Configuración":
        show_settings_page()

def show_home_page(restaurants_df, customers_df):
    """Página de inicio con métricas principales"""
    
    st.header("Panel de Control Principal")
    
    # Métricas principales
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Restaurantes", len(restaurants_df))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Clientes", len(customers_df))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        avg_rating = restaurants_df['rating'].mean()
        st.metric("Calificación Promedio", f"{avg_rating:.2f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        total_categories = restaurants_df['Principal_category'].nunique()
        st.metric("Categorías Únicas", total_categories)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Gráficos principales
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Distribución de Calificaciones")
        fig = px.histogram(
            restaurants_df, 
            x='rating', 
            nbins=20,
            title="Distribución de Calificaciones de Restaurantes",
            color_discrete_sequence=['#1f77b4']
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Distribución de Precios")
        price_counts = restaurants_df['price_label'].value_counts()
        fig = px.pie(
            values=price_counts.values,
            names=price_counts.index,
            title="Distribución de Rangos de Precio",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Top categorías
    st.subheader("Top 10 Categorías de Restaurantes")
    top_categories = restaurants_df['Principal_category'].value_counts().head(10)
    
    fig = px.bar(
        x=top_categories.values,
        y=top_categories.index,
        orientation='h',
        title="Top 10 Categorías Más Populares",
        color=top_categories.values,
        color_continuous_scale='Blues'
    )
    fig.update_layout(height=500, xaxis_title="Número de Restaurantes")
    st.plotly_chart(fig, use_container_width=True)

def show_recommendations_page(classic_recommender, customers_df):
    """Página de recomendaciones personalizadas (solo clásico)"""
    
    st.header("Sistema de Recomendaciones")
    
    if classic_recommender is None:
        st.error("El recomendador no está disponible.")
        return
    
    # Formulario de perfil de usuario
    st.subheader("Configura tu Perfil")
    
    col1, col2 = st.columns(2)
    
    with col1:
        estrato = st.selectbox(
            "Estrato Socioeconómico",
            ['bajo', 'medio', 'alto', 'muy alto'],
            help="Selecciona tu estrato socioeconómico"
        )
        
        consume_licor = st.selectbox(
            "¿Consumes alcohol?",
            ['Sí', 'No'],
            help="Indica si consumes bebidas alcohólicas"
        )
    
    with col2:
        preferencia = st.selectbox(
            "Preferencia Alimenticia",
            ['Carnes', 'Pescado', 'Mariscos', 'Vegetariano', 'Vegano', 'Otros'],
            help="Selecciona tu tipo de comida preferida"
        )
        
        min_rating = st.slider(
            "Calificación Mínima",
            min_value=1.0,
            max_value=5.0,
            value=4.0,
            step=0.1,
            help="Calificación mínima aceptable para los restaurantes"
        )
    
    # Usar solo el recomendador clásico (funcional y confiable)
    recommender_type = 'Clásico'
    
    # Botón de recomendación
    if st.button("Obtener Recomendaciones", type="primary"):
        
        # Spinner mientras se procesa
        with st.spinner("Generando recomendaciones personalizadas..."):
            
            try:
                # Usar solo el recomendador clásico (confiable y probado)
                recommender = classic_recommender
                
                # Generar recomendaciones usando solo el sistema clásico
                recommendations_df = recommender.recommend_restaurants(
                    consume_licor=consume_licor,
                    estrato_socioeconomico=estrato,
                    min_rating=min_rating,
                    n_recommendations=5,
                    preferencia_alimenticia=preferencia
                )
                
                # Mostrar recomendaciones
                st.subheader("Recomendaciones Personalizadas")
                
                # Mostrar recomendaciones con diseño compacto
                for i, (_, restaurant) in enumerate(recommendations_df.iterrows(), 1):
                    st.markdown(f'<div class="recommendation-card">', unsafe_allow_html=True)
                    
                    # Diseño más compacto con columnas ajustadas
                    col1, col2, col3, col4 = st.columns([3, 1, 1, 0.5])
                    
                    with col1:
                        # Nombre más pequeño y compacto
                        st.markdown(f'<h3 style="font-size: 1.1rem; margin: 0.2rem 0;">{i}. {restaurant["name"]}</h3>', unsafe_allow_html=True)
                        
                        # Información compacta en una línea
                        category_text = restaurant['Principal_category']
                        if restaurant['Secondary_category'] != 'No especificado':
                            category_text += f" • {restaurant['Secondary_category']}"
                        st.markdown(f'<p style="font-size: 0.85rem; margin: 0.1rem 0; color: #6c757d;">{category_text}</p>', unsafe_allow_html=True)
                    
                    with col2:
                        # Rating más compacto
                        st.markdown(f'''
                        <div style="text-align: center; padding: 0.3rem; background: #f8f9fa; border-radius: 6px; border: 1px solid #dee2e6;">
                            <div style="font-size: 0.75rem; color: #6c757d; margin: 0;">Rating</div>
                            <div style="font-size: 1rem; font-weight: 600; color: #2c3e50; margin: 0;">{restaurant["rating"]}</div>
                        </div>
                        ''', unsafe_allow_html=True)
                    
                    with col3:
                        # Precio más compacto
                        price_value = restaurant['price_label'] if 'price_label' in restaurant and restaurant['price_label'] != 'No especificado' else 'No disp.'
                        st.markdown(f'''
                        <div style="text-align: center; padding: 0.3rem; background: #f8f9fa; border-radius: 6px; border: 1px solid #dee2e6;">
                            <div style="font-size: 0.75rem; color: #6c757d; margin: 0;">Precio</div>
                            <div style="font-size: 0.85rem; font-weight: 600; color: #2c3e50; margin: 0;">{price_value}</div>
                        </div>
                        ''', unsafe_allow_html=True)
                    
                    with col4:
                        # Badge de rating visual
                        rating_color = '#28a745' if restaurant['rating'] >= 4.5 else '#ffc107' if restaurant['rating'] >= 4.0 else '#dc3545'
                        st.markdown(f'''
                        <div style="text-align: center; padding: 0.3rem;">
                            <div style="width: 12px; height: 12px; background: {rating_color}; border-radius: 50%; margin: 0 auto;"></div>
                        </div>
                        ''', unsafe_allow_html=True)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
            
            except Exception as e:
                st.error(f"Error generando recomendaciones: {e}")

def show_analysis_page(restaurants_df, customers_df):
    """Página de análisis avanzado"""
    
    st.header("📊 Análisis de Datos")
    
    # Tabs para diferentes análisis
    tab1, tab2, tab3 = st.tabs(["🍽️ Restaurantes", "👥 Clientes", "🔗 Correlaciones"])
    
    with tab1:
        st.subheader("Análisis de Restaurantes")
        
        # Estadísticas descriptivas
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Estadísticas de Calificaciones:**")
            rating_stats = restaurants_df['rating'].describe()
            for stat, value in rating_stats.items():
                st.write(f"• {stat.title()}: {value:.2f}")
        
        with col2:
            st.write("**Distribución por Precio:**")
            price_stats = restaurants_df['price_label'].value_counts()
            for price, count in price_stats.items():
                st.write(f"• {price}: {count} restaurantes")
        
        # Gráfico de dispersión: Rating vs Review Count
        fig = px.scatter(
            restaurants_df,
            x='review_count',
            y='rating',
            color='price_label',
            size='rating',
            hover_name='name',
            title="Relación: Calificación vs Número de Reviews",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("Análisis de Clientes")
        
        # Distribución por estrato
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.pie(
                customers_df['estrato_socioeconomico'].value_counts(),
                values=customers_df['estrato_socioeconomico'].value_counts().values,
                names=customers_df['estrato_socioeconomico'].value_counts().index,
                title="Distribución por Estrato Socioeconómico"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.histogram(
                customers_df,
                x='edad',
                nbins=20,
                title="Distribución por Edad",
                color_discrete_sequence=['#2ca02c']
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Análisis de consumo de licor por estrato
        consumption_by_stratum = pd.crosstab(
            customers_df['estrato_socioeconomico'],
            customers_df['consume_licor'],
            normalize='index'
        ) * 100
        
        fig = px.bar(
            consumption_by_stratum.reset_index(),
            x='estrato_socioeconomico',
            y='Sí',
            title="Porcentaje de Consumo de Licor por Estrato",
            labels={'Sí': 'Porcentaje que consume licor', 'estrato_socioeconomico': 'Estrato'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Análisis de Correlaciones")
        
        # Correlación entre variables numéricas de clientes
        numeric_cols = ['edad', 'ingresos_mensuales', 'promedio_gasto_comida', 'frecuencia_visita']
        correlation_matrix = customers_df[numeric_cols].corr()
        
        fig = px.imshow(
            correlation_matrix,
            text_auto=True,
            aspect="auto",
            title="Matriz de Correlación - Variables de Clientes",
            color_continuous_scale='RdBu_r'
        )
        st.plotly_chart(fig, use_container_width=True)

def show_data_exploration_page(restaurants_df, customers_df):
    """Página para exploración interactiva de datos"""
    
    st.header("🔍 Exploración de Datos")
    
    # Selector de dataset
    dataset_choice = st.radio(
        "Selecciona Dataset para Explorar:",
        ["Restaurantes", "Clientes"]
    )
    
    if dataset_choice == "Restaurantes":
        df = restaurants_df
        
        # Filtros
        st.subheader("🔍 Filtros")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            min_rating = st.slider("Calificación Mínima", 1.0, 5.0, 1.0)
            max_rating = st.slider("Calificación Máxima", 1.0, 5.0, 5.0)
        
        with col2:
            selected_categories = st.multiselect(
                "Categorías",
                options=df['Principal_category'].unique(),
                default=[]
            )
        
        with col3:
            selected_prices = st.multiselect(
                "Rango de Precios",
                options=df['price_label'].unique(),
                default=[]
            )
        
        # Aplicar filtros
        df_filtered = df[
            (df['rating'] >= min_rating) &
            (df['rating'] <= max_rating)
        ]
        
        if selected_categories:
            df_filtered = df_filtered[df_filtered['Principal_category'].isin(selected_categories)]
        
        if selected_prices:
            df_filtered = df_filtered[df_filtered['price_label'].isin(selected_prices)]
        
        st.write(f"**Resultados:** {len(df_filtered)} de {len(df)} restaurantes")
        
        # Tabla de resultados
        st.dataframe(
            df_filtered[['name', 'Principal_category', 'rating', 'price_label', 'review_count']],
            use_container_width=True
        )
        
    else:  # Clientes
        df = customers_df
        
        # Filtros
        st.subheader("🔍 Filtros")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            age_range = st.slider("Rango de Edad", 18, 80, (18, 80))
        
        with col2:
            selected_strata = st.multiselect(
                "Estratos",
                options=df['estrato_socioeconomico'].unique(),
                default=[]
            )
        
        with col3:
            alcohol_filter = st.selectbox(
                "Consumo de Alcohol",
                ["Todos", "Sí", "No"]
            )
        
        # Aplicar filtros
        df_filtered = df[
            (df['edad'] >= age_range[0]) &
            (df['edad'] <= age_range[1])
        ]
        
        if selected_strata:
            df_filtered = df_filtered[df_filtered['estrato_socioeconomico'].isin(selected_strata)]
        
        if alcohol_filter != "Todos":
            df_filtered = df_filtered[df_filtered['consume_licor'] == alcohol_filter]
        
        st.write(f"**Resultados:** {len(df_filtered)} de {len(df)} clientes")
        
        # Tabla de resultados
        st.dataframe(
            df_filtered[['nombre', 'apellido', 'edad', 'estrato_socioeconomico', 'preferencias_alimenticias', 'consume_licor']],
            use_container_width=True
        )

def show_settings_page():
    """Página de configuración"""
    
    st.header("⚙️ Configuración del Sistema")
    
    # Información del sistema
    st.subheader("📋 Información del Sistema")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Configuración Actual:**")
        st.write(f"• Data Path: {config.data_path}")
        st.write(f"• Output Path: {config.output_path}")
        st.write(f"• Debug Mode: {config.debug}")
        st.write(f"• Log Level: {config.log_level}")
    
    with col2:
        st.write("**Versiones:**")
        st.write("• Python: 3.8+")
        st.write("• Streamlit: Latest")
        st.write("• Pandas: 1.5.0+")
        st.write("• Plotly: 5.0+")
    
    # Métricas de rendimiento
    st.subheader("📊 Métricas de Rendimiento")
    
    # Placeholder para métricas en tiempo real
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("API Response Time", "120ms", "-15ms")
    
    with col2:
        st.metric("Cache Hit Rate", "78%", "+5%")
    
    with col3:
        st.metric("Active Users", "42", "+8")
    
    with col4:
        st.metric("Recommendations/hour", "156", "+23")

if __name__ == "__main__":
    main()
