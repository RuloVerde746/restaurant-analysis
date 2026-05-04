"""
Utilidades Comunes del Proyecto
Funciones reutilizables para análisis de datos y visualización
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import List, Dict, Optional, Tuple, Any
import logging
from pathlib import Path

# Configuración de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def setup_plot_style() -> None:
    """Configurar estilo para gráficos"""
    plt.style.use('seaborn-v0_8')
    sns.set_palette("husl")
    
    # Configuración para matplotlib
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 12
    plt.rcParams['axes.titlesize'] = 16
    plt.rcParams['axes.labelsize'] = 14
    plt.rcParams['xtick.labelsize'] = 12
    plt.rcParams['ytick.labelsize'] = 12
    plt.rcParams['legend.fontsize'] = 12


def load_data_safe(file_path: str | Path, **kwargs) -> pd.DataFrame:
    """
    Cargar datos de forma segura con manejo de errores
    
    Args:
        file_path: Ruta al archivo
        **kwargs: Argumentos adicionales para pandas read_csv
        
    Returns:
        DataFrame con los datos cargados
        
    Raises:
        FileNotFoundError: Si el archivo no existe
        ValueError: Si hay errores en el formato
    """
    try:
        file_path = Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {file_path}")
        
        logger.info(f"Cargando datos desde: {file_path}")
        df = pd.read_csv(file_path, **kwargs)
        
        logger.info(f"Datos cargados exitosamente: {df.shape[0]} filas, {df.shape[1]} columnas")
        return df
        
    except Exception as e:
        logger.error(f"Error al cargar datos: {e}")
        raise


def clean_data_basic(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpieza básica de datos
    
    Args:
        df: DataFrame original
        
    Returns:
        DataFrame limpio
    """
    logger.info("Iniciando limpieza básica de datos")
    
    # Copia para no modificar el original
    df_clean = df.copy()
    
    # Eliminar duplicados
    initial_rows = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    duplicates_removed = initial_rows - len(df_clean)
    
    if duplicates_removed > 0:
        logger.info(f"Eliminados {duplicates_removed} registros duplicados")
    
    # Reportar valores nulos
    null_counts = df_clean.isnull().sum()
    if null_counts.any():
        logger.warning("Valores nulos encontrados:")
        for col, count in null_counts.items():
            if count > 0:
                logger.warning(f"  {col}: {count} ({count/len(df_clean)*100:.1f}%)")
    
    return df_clean


def calculate_summary_statistics(df: pd.DataFrame, numeric_cols: Optional[List[str]] = None) -> Dict[str, Any]:
    """
    Calcular estadísticas descriptivas
    
    Args:
        df: DataFrame de datos
        numeric_cols: Lista de columnas numéricas (opcional)
        
    Returns:
        Diccionario con estadísticas
    """
    if numeric_cols is None:
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    stats = {}
    
    for col in numeric_cols:
        if col in df.columns:
            stats[col] = {
                'mean': df[col].mean(),
                'median': df[col].median(),
                'std': df[col].std(),
                'min': df[col].min(),
                'max': df[col].max(),
                'q25': df[col].quantile(0.25),
                'q75': df[col].quantile(0.75),
                'null_count': df[col].isnull().sum(),
                'null_percentage': (df[col].isnull().sum() / len(df)) * 100
            }
    
    return stats


def create_categorical_analysis(df: pd.DataFrame, categorical_cols: List[str]) -> Dict[str, pd.DataFrame]:
    """
    Análisis de variables categóricas
    
    Args:
        df: DataFrame de datos
        categorical_cols: Lista de columnas categóricas
        
    Returns:
        Diccionario con tablas de frecuencia
    """
    analysis = {}
    
    for col in categorical_cols:
        if col in df.columns:
            # Tabla de frecuencias
            freq_table = df[col].value_counts().to_frame('count')
            freq_table['percentage'] = (freq_table['count'] / len(df)) * 100
            freq_table['cumulative_percentage'] = freq_table['percentage'].cumsum()
            
            analysis[col] = freq_table
    
    return analysis


def plot_distribution(
    df: pd.DataFrame,
    column: str,
    plot_type: str = 'hist',
    title: Optional[str] = None,
    save_path: Optional[str] = None,
    **kwargs
) -> None:
    """
    Crear gráfico de distribución
    
    Args:
        df: DataFrame de datos
        column: Columna a graficar
        plot_type: Tipo de gráfico ('hist', 'box', 'violin', 'bar')
        title: Título del gráfico
        save_path: Ruta para guardar el gráfico
        **kwargs: Argumentos adicionales para el gráfico
    """
    setup_plot_style()
    
    if title is None:
        title = f'Distribución de {column}'
    
    plt.figure(figsize=kwargs.get('figsize', (12, 8)))
    
    if plot_type == 'hist':
        if df[column].dtype in ['int64', 'float64']:
            plt.hist(df[column].dropna(), bins=kwargs.get('bins', 30), alpha=0.7, edgecolor='black')
            plt.xlabel(column)
            plt.ylabel('Frecuencia')
        else:
            # Para variables categóricas
            df[column].value_counts().plot(kind='bar', alpha=0.7)
            plt.xlabel(column)
            plt.ylabel('Frecuencia')
            plt.xticks(rotation=45)
    
    elif plot_type == 'box':
        plt.boxplot(df[column].dropna())
        plt.ylabel(column)
    
    elif plot_type == 'violin':
        sns.violinplot(data=df, y=column)
    
    elif plot_type == 'bar' and df[column].dtype == 'object':
        df[column].value_counts().plot(kind='bar', alpha=0.7)
        plt.xlabel(column)
        plt.ylabel('Frecuencia')
        plt.xticks(rotation=45)
    
    plt.title(title)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        logger.info(f"Gráfico guardado en: {save_path}")
    
    plt.show()


def plot_correlation_matrix(
    df: pd.DataFrame,
    columns: Optional[List[str]] = None,
    title: str = 'Matriz de Correlación',
    save_path: Optional[str] = None
) -> None:
    """
    Crear matriz de correlación
    
    Args:
        df: DataFrame de datos
        columns: Columnas a incluir (opcional)
        title: Título del gráfico
        save_path: Ruta para guardar el gráfico
    """
    setup_plot_style()
    
    if columns is None:
        # Seleccionar solo columnas numéricas
        columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    # Calcular matriz de correlación
    corr_matrix = df[columns].corr()
    
    plt.figure(figsize=(12, 10))
    sns.heatmap(
        corr_matrix,
        annot=True,
        cmap='coolwarm',
        center=0,
        square=True,
        linewidths=0.5,
        fmt='.2f'
    )
    
    plt.title(title)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        logger.info(f"Matriz de correlación guardada en: {save_path}")
    
    plt.show()


def create_cross_tab_analysis(
    df: pd.DataFrame,
    col1: str,
    col2: str,
    normalize: bool = False
) -> pd.DataFrame:
    """
    Crear tabla cruzada con análisis
    
    Args:
        df: DataFrame de datos
        col1: Primera columna
        col2: Segunda columna
        normalize: Si normalizar los valores
        
    Returns:
        DataFrame con tabla cruzada
    """
    cross_tab = pd.crosstab(
        df[col1],
        df[col2],
        normalize=normalize,
        margins=True,
        margins_name='Total'
    )
    
    return cross_tab


def export_clean_data(
    df: pd.DataFrame,
    filename: str,
    output_dir: str = 'output',
    index: bool = False
) -> str:
    """
    Exportar datos limpios a CSV
    
    Args:
        df: DataFrame a exportar
        filename: Nombre del archivo
        output_dir: Directorio de salida
        index: Si incluir índice
        
    Returns:
        Ruta del archivo guardado
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    full_path = output_path / filename
    
    df.to_csv(full_path, index=index, encoding='utf-8')
    logger.info(f"Datos exportados a: {full_path}")
    
    return str(full_path)


def validate_data_quality(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Validar calidad de datos
    
    Args:
        df: DataFrame a validar
        
    Returns:
        Diccionario con métricas de calidad
    """
    # Excluir columnas con tipos no hashables para duplicated()
    hashable_cols = df.select_dtypes(exclude=['object']).columns
    duplicate_count = df.duplicated(subset=hashable_cols if len(hashable_cols) > 0 else None).sum()
    
    quality_report = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'duplicate_rows': duplicate_count,
        'duplicate_percentage': (duplicate_count / len(df)) * 100,
        'null_values': df.isnull().sum().sum(),
        'null_percentage': (df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100,
        'numeric_columns': df.select_dtypes(include=[np.number]).columns.tolist(),
        'categorical_columns': df.select_dtypes(include=['object']).columns.tolist(),
        'memory_usage_mb': df.memory_usage(deep=True).sum() / 1024 / 1024
    }
    
    # Calcular calidad por columna
    column_quality = {}
    for col in df.columns:
        column_quality[col] = {
            'null_count': df[col].isnull().sum(),
            'null_percentage': (df[col].isnull().sum() / len(df)) * 100,
            'unique_values': df[col].nunique(),
            'data_type': str(df[col].dtype)
        }
    
    quality_report['column_quality'] = column_quality
    
    return quality_report


def log_data_info(df: pd.DataFrame, dataset_name: str = "Dataset") -> None:
    """
    Registrar información básica del dataset
    
    Args:
        df: DataFrame a analizar
        dataset_name: Nombre del dataset
    """
    logger.info(f"=== Información del {dataset_name} ===")
    logger.info(f"Dimensiones: {df.shape}")
    logger.info(f"Columnas: {list(df.columns)}")
    logger.info(f"Tipos de datos:\n{df.dtypes.value_counts()}")
    logger.info(f"Valores nulos: {df.isnull().sum().sum()}")
    logger.info(f"Memoria usada: {df.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    # Ejemplos de uso
    pass
