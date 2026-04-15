import requests
from typing import Dict, Optional, List
import logging

# Configurar logging
logger = logging.getLogger(__name__)


class GeocodingAPI:
    """
    Clase para interactuar con la API de Geocodificación de Open-Meteo.
    Convierte nombres de ciudades en coordenadas (latitud, longitud).
    """
    
    BASE_URL = "https://geocoding-api.open-meteo.com/v1/search"
    TIMEOUT = 5  # segundos
    
    @staticmethod
    def obtener_coordenadas(ciudad: str) -> Optional[Dict]:
        """
        Obtiene las coordenadas de una ciudad.
        
        Args:
            ciudad: Nombre de la ciudad
            
        Returns:
            Diccionario con datos de ubicación o None si falla
            
        Raises:
            requests.RequestException: Errores de conexión
        """
        try:
            params = {
                "name": ciudad,
                "count": 1,
                "language": "es"
            }
            
            response = requests.get(GeocodingAPI.BASE_URL, params=params, timeout=GeocodingAPI.TIMEOUT)
            response.raise_for_status()
            
            datos = response.json()
            
            if not datos.get("results"):
                logger.warning(f"No se encontró la ciudad: {ciudad}")
                return None
            
            return datos["results"][0]
            
        except requests.exceptions.Timeout:
            logger.error(f"Timeout al geocodificar '{ciudad}'")
            raise
        except requests.exceptions.ConnectionError:
            logger.error(f"Error de conexión al geocodificar '{ciudad}'")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"Error en solicitud de geocodificación: {e}")
            raise


class WeatherAPI:
    """
    Clase para interactuar con la API de Clima de Open-Meteo.
    Obtiene datos del clima actual y pronósticos basado en coordenadas.
    """
    
    BASE_URL = "https://api.open-meteo.com/v1/forecast"
    TIMEOUT = 5  # segundos
    
    @staticmethod
    def obtener_clima_actual(latitud: float, longitud: float) -> Optional[Dict]:
        """
        Obtiene el clima actual para unas coordenadas dadas.
        
        Args:
            latitud: Latitud de la ubicación
            longitud: Longitud de la ubicación
            
        Returns:
            Diccionario con datos del clima o None si falla
            
        Raises:
            requests.RequestException: Errores de conexión
        """
        try:
            params = {
                "latitude": latitud,
                "longitude": longitud,
                "current": "temperature_2m,weather_code,wind_speed_10m",
                "temperature_unit": "celsius"
            }
            
            response = requests.get(WeatherAPI.BASE_URL, params=params, timeout=WeatherAPI.TIMEOUT)
            response.raise_for_status()
            
            datos = response.json()
            
            if not datos.get("current"):
                logger.warning(f"No se obtuvieron datos de clima actual para ({latitud}, {longitud})")
                return None
            
            return datos["current"]
            
        except requests.exceptions.Timeout:
            logger.error(f"Timeout al obtener clima actual para ({latitud}, {longitud})")
            raise
        except requests.exceptions.ConnectionError:
            logger.error(f"Error de conexión al obtener clima actual")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"Error en solicitud de clima actual: {e}")
            raise
    
    @staticmethod
    def obtener_pronostico_dias(latitud: float, longitud: float, dias: int = 3) -> Optional[Dict]:
        """
        Obtiene el pronóstico de clima para los próximos días.
        
        Args:
            latitud: Latitud de la ubicación
            longitud: Longitud de la ubicación
            dias: Número de días a pronosticar (1-16, por defecto 3)
            
        Returns:
            Diccionario con datos del pronóstico o None si falla
            
        Raises:
            requests.RequestException: Errores de conexión
        """
        try:
            # Limitar días a máximo 16 (límite de la API)
            dias = min(dias, 16)
            
            params = {
                "latitude": latitud,
                "longitude": longitud,
                "daily": "temperature_2m_max,temperature_2m_min,weather_code,wind_speed_10m_max,precipitation_probability_max",
                "temperature_unit": "celsius",
                "timezone": "auto"
            }
            
            response = requests.get(WeatherAPI.BASE_URL, params=params, timeout=WeatherAPI.TIMEOUT)
            response.raise_for_status()
            
            datos = response.json()
            
            if not datos.get("daily"):
                logger.warning(f"No se obtuvieron datos de pronóstico para ({latitud}, {longitud})")
                return None
            
            return datos["daily"]
            
        except requests.exceptions.Timeout:
            logger.error(f"Timeout al obtener pronóstico para ({latitud}, {longitud})")
            raise
        except requests.exceptions.ConnectionError:
            logger.error(f"Error de conexión al obtener pronóstico")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"Error en solicitud de pronóstico: {e}")
            raise