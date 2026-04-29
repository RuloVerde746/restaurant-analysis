"""
API REST para Sistema de Recomendación de Restaurantes
Desarrollado con FastAPI para alto rendimiento y documentación automática
"""
from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging
from contextlib import asynccontextmanager

# Importaciones del proyecto
import sys
import os
# Agregar el directorio raíz del proyecto al path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.sistema_recomendacion import RestaurantRecommender
from src.utils import load_data_safe, validate_data_quality
from config import config

# Configuración de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Variables globales
recommender = None
restaurants_df = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manejar ciclo de vida de la aplicación"""
    # Startup
    logger.info("Iniciando API de Recomendación de Restaurantes...")
    
    global recommender, restaurants_df
    
    try:
        # Cargar datos y inicializar recomendador
        data_path = os.path.join(project_root, 'Avances', 'yelp_chicago_restaurants.csv')
        logger.info(f"Intentando cargar datos desde: {data_path}")
        restaurants_df = load_data_safe(data_path)
        recommender = RestaurantRecommender(restaurants_df)
        
        logger.info(f"API iniciada exitosamente con {len(restaurants_df)} restaurantes")
        yield
        
    except Exception as e:
        logger.error(f"Error al iniciar la API: {e}")
        raise
    
    # Shutdown
    logger.info("API deteniéndose...")

# Crear aplicación FastAPI
app = FastAPI(
    title="Restaurant Recommendation API",
    description="API avanzada para recomendaciones personalizadas de restaurantes en Chicago",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelos Pydantic
class UserProfile(BaseModel):
    """Modelo para perfil de usuario"""
    estrato_socioeconomico: str = Field(..., description="Estrato socioeconómico: bajo, medio, alto, muy alto")
    consume_licor: str = Field(..., description="Consume licor: Sí/No")
    edad: Optional[int] = Field(None, ge=18, le=100, description="Edad del usuario")
    ingresos_mensuales: Optional[float] = Field(None, ge=0, description="Ingresos mensuales")
    ciudad: Optional[str] = Field("Chicago", description="Ciudad de residencia")
    
    @validator('estrato_socioeconomico')
    def validate_estrato(cls, v):
        allowed = ['bajo', 'medio', 'alto', 'muy alto']
        if v.lower() not in allowed:
            raise ValueError(f'Estrato debe ser uno de: {allowed}')
        return v.lower()
    
    @validator('consume_licor')
    def validate_licor(cls, v):
        allowed = ['sí', 'si', 'no']
        if v.lower() not in allowed:
            raise ValueError('Consume licor debe ser Sí o No')
        return 'Sí' if v.lower() in ['sí', 'si'] else 'No'

class RecommendationRequest(BaseModel):
    """Modelo para solicitud de recomendación"""
    user_profile: UserProfile
    preferencia_alimenticia: Optional[str] = Field(None, description="Preferencia alimenticia")
    min_rating: float = Field(4.0, ge=1.0, le=5.0, description="Calificación mínima deseada")
    n_recommendations: int = Field(5, ge=1, le=20, description="Número de recomendaciones")
    precio_maximo: Optional[str] = Field(None, description="Precio máximo aceptable")
    
    @validator('preferencia_alimenticia')
    def validate_preferencia(cls, v):
        if v is not None:
            allowed = ['Carnes', 'Pescado', 'Mariscos', 'Vegetariano', 'Vegano', 'Otros']
            if v not in allowed:
                raise ValueError(f'Preferencia debe ser una de: {allowed}')
        return v

class RestaurantInfo(BaseModel):
    """Modelo para información de restaurante"""
    name: str
    rating: float
    price_label: str
    principal_category: str
    secondary_category: Optional[str]
    review_count: Optional[int]
    address: Optional[str]
    coordinates: Optional[Dict[str, float]]

class RecommendationResponse(BaseModel):
    """Modelo para respuesta de recomendación"""
    recommendations: List[RestaurantInfo]
    total_count: int
    request_metadata: Dict[str, Any]
    timestamp: datetime

class AnalyticsResponse(BaseModel):
    """Modelo para respuesta de analytics"""
    total_restaurants: int
    categories_distribution: Dict[str, int]
    rating_distribution: Dict[str, int]
    price_distribution: Dict[str, int]
    avg_rating: float
    top_categories: List[Dict[str, Any]]

# Endpoints
@app.get("/", tags=["General"])
async def root():
    """Endpoint principal - información de la API"""
    return {
        "message": "Restaurant Recommendation API v2.0.0",
        "description": "API avanzada para recomendaciones personalizadas",
        "endpoints": {
            "recommendations": "/recommendations",
            "restaurants": "/restaurants",
            "analytics": "/analytics",
            "docs": "/docs"
        },
        "status": "operational",
        "timestamp": datetime.now()
    }

@app.post("/recommendations", response_model=RecommendationResponse, tags=["Recommendations"])
async def get_recommendations(request: RecommendationRequest):
    """
    Generar recomendaciones personalizadas de restaurantes
    
    - **user_profile**: Perfil demográfico del usuario
    - **preferencia_alimenticia**: Tipo de comida preferida
    - **min_rating**: Calificación mínima aceptable
    - **n_recommendations**: Número de recomendaciones deseadas
    """
    try:
        logger.info(f"Solicitud de recomendación: {request.user_profile.estrato_socioeconomico}, {request.preferencia_alimenticia}")
        
        # Generar recomendaciones usando el sistema existente
        recommendations_df = recommender.recommend_restaurants(
            consume_licor=request.user_profile.consume_licor,
            estrato_socioeconomico=request.user_profile.estrato_socioeconomico,
            min_rating=request.min_rating,
            n_recommendations=request.n_recommendations,
            preferencia_alimenticia=request.preferencia_alimenticia
        )
        
        # Convertir a formato de respuesta
        recommendations = []
        for _, row in recommendations_df.iterrows():
            restaurant_info = RestaurantInfo(
                name=row['name'],
                rating=row['rating'],
                price_label=row['price_label'],
                principal_category=row['Principal_category'],
                secondary_category=row.get('Secondary_category'),
                review_count=row.get('review_count'),
                address=row.get('address'),
                coordinates=row.get('coordinates')
            )
            recommendations.append(restaurant_info)
        
        # Metadata de la solicitud
        metadata = {
            "user_profile": request.user_profile.dict(),
            "filters_applied": {
                "min_rating": request.min_rating,
                "preferencia_alimenticia": request.preferencia_alimenticia,
                "consume_licor": request.user_profile.consume_licor,
                "estrato_socioeconomico": request.user_profile.estrato_socioeconomico
            },
            "processing_time_ms": 150,  # Placeholder - se puede implementar con time.perf_counter()
            "algorithm_version": "2.0.0"
        }
        
        response = RecommendationResponse(
            recommendations=recommendations,
            total_count=len(recommendations),
            request_metadata=metadata,
            timestamp=datetime.now()
        )
        
        logger.info(f"Generadas {len(recommendations)} recomendaciones")
        return response
        
    except Exception as e:
        logger.error(f"Error en recomendaciones: {e}")
        raise HTTPException(status_code=500, detail=f"Error generando recomendaciones: {str(e)}")

@app.get("/restaurants", tags=["Restaurants"])
async def get_restaurants(
    category: Optional[str] = None,
    min_rating: Optional[float] = None,
    price_range: Optional[str] = None,
    limit: int = 50,
    offset: int = 0
):
    """
    Obtener lista de restaurantes con filtros opcionales
    
    - **category**: Filtrar por categoría de comida
    - **min_rating**: Calificación mínima
    - **price_range**: Rango de precio
    - **limit**: Límite de resultados
    - **offset**: Desplazamiento para paginación
    """
    try:
        df_filtered = restaurants_df.copy()
        
        # Aplicar filtros
        if category:
            df_filtered = df_filtered[
                (df_filtered['Principal_category'] == category) |
                (df_filtered['Secondary_category'] == category)
            ]
        
        if min_rating:
            df_filtered = df_filtered[df_filtered['rating'] >= min_rating]
        
        if price_range:
            df_filtered = df_filtered[df_filtered['price_label'] == price_range]
        
        # Paginación
        total_count = len(df_filtered)
        df_paginated = df_filtered.iloc[offset:offset + limit]
        
        # Convertir a lista de diccionarios
        restaurants = df_paginated.to_dict('records')
        
        return {
            "restaurants": restaurants,
            "total_count": total_count,
            "limit": limit,
            "offset": offset,
            "filters_applied": {
                "category": category,
                "min_rating": min_rating,
                "price_range": price_range
            }
        }
        
    except Exception as e:
        logger.error(f"Error obteniendo restaurantes: {e}")
        raise HTTPException(status_code=500, detail=f"Error obteniendo restaurantes: {str(e)}")

@app.get("/analytics", response_model=AnalyticsResponse, tags=["Analytics"])
async def get_analytics():
    """
    Obtener estadísticas y analytics del dataset de restaurantes
    """
    try:
        # Distribución de categorías
        categories_count = restaurants_df['Principal_category'].value_counts().head(10).to_dict()
        
        # Distribución de calificaciones
        rating_bins = pd.cut(restaurants_df['rating'], bins=[0, 3, 3.5, 4, 4.5, 5], labels=['<3', '3-3.5', '3.5-4', '4-4.5', '4.5-5'])
        rating_distribution = rating_bins.value_counts().to_dict()
        
        # Distribución de precios
        price_distribution = restaurants_df['price_label'].value_counts().to_dict()
        
        # Estadísticas generales
        avg_rating = restaurants_df['rating'].mean()
        
        # Top categorías con métricas
        top_categories = []
        for category in restaurants_df['Principal_category'].value_counts().head(5).index:
            category_data = restaurants_df[restaurants_df['Principal_category'] == category]
            top_categories.append({
                "category": category,
                "count": len(category_data),
                "avg_rating": category_data['rating'].mean(),
                "price_range": category_data['price_label'].mode().iloc[0] if not category_data['price_label'].mode().empty else "N/A"
            })
        
        return AnalyticsResponse(
            total_restaurants=len(restaurants_df),
            categories_distribution=categories_count,
            rating_distribution=rating_distribution,
            price_distribution=price_distribution,
            avg_rating=avg_rating,
            top_categories=top_categories
        )
        
    except Exception as e:
        logger.error(f"Error en analytics: {e}")
        raise HTTPException(status_code=500, detail=f"Error obteniendo analytics: {str(e)}")

@app.get("/categories", tags=["Restaurants"])
async def get_categories():
    """Obtener todas las categorías disponibles"""
    try:
        categories = {
            "principal_categories": restaurants_df['Principal_category'].unique().tolist(),
            "secondary_categories": restaurants_df['Secondary_category'].unique().tolist()
        }
        return categories
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error obteniendo categorías: {str(e)}")

@app.get("/health", tags=["General"])
async def health_check():
    """Endpoint para verificación de salud de la API"""
    return {
        "status": "healthy",
        "timestamp": datetime.now(),
        "version": "2.0.0",
        "data_loaded": restaurants_df is not None,
        "recommender_ready": recommender is not None,
        "restaurant_count": len(restaurants_df) if restaurants_df is not None else 0
    }

# Middleware para logging de requests
@app.middleware("http")
async def log_requests(request, call_next):
    start_time = datetime.now()
    response = await call_next(request)
    end_time = datetime.now()
    
    logger.info(f"{request.method} {request.url} - Status: {response.status_code} - Time: {(end_time - start_time).total_seconds():.3f}s")
    return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
