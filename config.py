"""
Configuración del Proyecto - Gestión de Variables de Entorno
"""
import os
from pathlib import Path
from typing import Optional

# Configuración de rutas del proyecto
BASE_DIR = Path(__file__).parent.absolute()
DATA_DIR = BASE_DIR / "Datos"
OUTPUT_DIR = BASE_DIR / "output"

class Config:
    """Clase para manejar la configuración del proyecto"""
    
    def __init__(self):
        # Cargar variables de entorno
        self._load_env()
    
    def _load_env(self):
        """Cargar variables de entorno desde archivo .env"""
        try:
            from dotenv import load_dotenv
            load_dotenv()
        except ImportError:
            print("Advertencia: python-dotenv no instalado. Usa pip install python-dotenv")
    
    @property
    def yelp_api_key(self) -> Optional[str]:
        """API Key de Yelp"""
        return os.getenv('YELP_API_KEY')
    
    @property
    def google_maps_api_key(self) -> Optional[str]:
        """API Key de Google Maps"""
        return os.getenv('GOOGLE_MAPS_API_KEY')
    
    @property
    def db_host(self) -> str:
        """Host de base de datos"""
        return os.getenv('DB_HOST', 'localhost')
    
    @property
    def db_port(self) -> int:
        """Puerto de base de datos"""
        return int(os.getenv('DB_PORT', '5432'))
    
    @property
    def db_name(self) -> str:
        """Nombre de base de datos"""
        return os.getenv('DB_NAME', 'restaurantes_db')
    
    @property
    def db_user(self) -> str:
        """Usuario de base de datos"""
        return os.getenv('DB_USER', 'postgres')
    
    @property
    def db_password(self) -> Optional[str]:
        """Contraseña de base de datos"""
        return os.getenv('DB_PASSWORD')
    
    @property
    def debug(self) -> bool:
        """Modo debug"""
        return os.getenv('DEBUG', 'False').lower() == 'true'
    
    @property
    def log_level(self) -> str:
        """Nivel de logging"""
        return os.getenv('LOG_LEVEL', 'INFO')
    
    @property
    def max_retries(self) -> int:
        """Máximo número de reintentos"""
        return int(os.getenv('MAX_RETRIES', '3'))
    
    @property
    def data_path(self) -> Path:
        """Ruta de datos"""
        return Path(os.getenv('DATA_PATH', DATA_DIR))
    
    @property
    def output_path(self) -> Path:
        """Ruta de salida"""
        return Path(os.getenv('OUTPUT_PATH', OUTPUT_DIR))
    
    @property
    def timezone(self) -> str:
        """Zona horaria"""
        return os.getenv('TIMEZONE', 'America/Chicago')
    
    @property
    def language(self) -> str:
        """Idioma"""
        return os.getenv('LANGUAGE', 'es')

# Instancia global de configuración
config = Config()

# Verificar que las rutas existan
def ensure_directories():
    """Crear directorios si no existen"""
    DATA_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

# Llamar al inicio del módulo
ensure_directories()
