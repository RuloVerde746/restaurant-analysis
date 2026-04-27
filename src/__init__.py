"""
Módulo de Análisis de Restaurantes Chicago
Paquete principal para análisis de datos y sistema de recomendación
"""

__version__ = "1.0.0"
__author__ = "Matías Gutiérrez"

from .sistema_recomendacion import (
    RestaurantRecommender,
    interactive_recommendation_system,
    recomendar_bares_personalizado,
    pedir_recomendacion
)

from .utils import (
    setup_plot_style,
    load_data_safe,
    clean_data_basic,
    calculate_summary_statistics,
    create_categorical_analysis,
    plot_distribution,
    plot_correlation_matrix,
    create_cross_tab_analysis,
    export_clean_data,
    validate_data_quality,
    log_data_info
)

__all__ = [
    'RestaurantRecommender',
    'interactive_recommendation_system',
    'recomendar_bares_personalizado',
    'pedir_recomendacion',
    'setup_plot_style',
    'load_data_safe',
    'clean_data_basic',
    'calculate_summary_statistics',
    'create_categorical_analysis',
    'plot_distribution',
    'plot_correlation_matrix',
    'create_cross_tab_analysis',
    'export_clean_data',
    'validate_data_quality',
    'log_data_info'
]
