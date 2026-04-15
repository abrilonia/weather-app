import logging
from typing import Optional
from weather_app.api import GeocodingAPI, WeatherAPI
from weather_app.models import (
    Ubicacion, Clima, PronosticoClima, 
    ClimaPronosticado, PronosticoExtendido, CodigoClima
)

logger = logging.getLogger(__name__)


class ClimaCiudadService:
    """
    Servicio principal para obtener el clima de una ciudad.
    Orquesta las llamadas a las APIs y maneja los errores.
    """
    
    @staticmethod
    def obtener_clima_ciudad(nombre_ciudad: str) -> Optional[PronosticoClima]:
        """
        Obtiene el clima actual de una ciudad.
        
        Args:
            nombre_ciudad: Nombre de la ciudad
            
        Returns:
            PronosticoClima con la información del clima, o None si hay error
            
        Raises:
            TypeError: Si el nombre_ciudad no es un string
            ValueError: Si el nombre_ciudad está vacío
        """
        
        # Validar entrada
        if not isinstance(nombre_ciudad, str):
            raise TypeError(f"El nombre de la ciudad debe ser string, recibió {type(nombre_ciudad).__name__}")
        
        if not nombre_ciudad.strip():
            raise ValueError("El nombre de la ciudad no puede estar vacío")
        
        try:
            # Paso 1: Obtener coordenadas
            logger.info(f"Buscando coordenadas para: {nombre_ciudad}")
            datos_ubicacion = GeocodingAPI.obtener_coordenadas(nombre_ciudad)
            
            if not datos_ubicacion:
                logger.warning(f"Ciudad no encontrada: {nombre_ciudad}")
                raise ValueError(f"No se encontró la ciudad: {nombre_ciudad}")
            
            # Crear objeto Ubicacion
            ubicacion = Ubicacion(
                nombre=datos_ubicacion.get("name"),
                pais=datos_ubicacion.get("country"),
                latitud=datos_ubicacion.get("latitude"),
                longitud=datos_ubicacion.get("longitude")
            )
            
            logger.info(f"Ubicación encontrada: {ubicacion}")
            
            # Paso 2: Obtener clima actual
            logger.info(f"Obteniendo clima para {ubicacion}")
            datos_clima = WeatherAPI.obtener_clima_actual(ubicacion.latitud, ubicacion.longitud)
            
            if not datos_clima:
                logger.error(f"No se pudo obtener el clima para {ubicacion}")
                raise ValueError(f"No se pudo obtener el clima para {ubicacion}")
            
            # Crear objeto Clima
            clima = Clima(
                temperatura=datos_clima.get("temperature_2m"),
                velocidad_viento=datos_clima.get("wind_speed_10m"),
                codigo_clima=datos_clima.get("weather_code")
            )
            
            logger.info(f"Clima obtenido: {clima}")
            
            # Paso 3: Retornar pronóstico completo
            pronostico = PronosticoClima(ubicacion=ubicacion, clima=clima)
            
            return pronostico
            
        except (TypeError, ValueError) as e:
            logger.error(f"Error de validación: {e}")
            raise
        except Exception as e:
            logger.error(f"Error inesperado al obtener clima: {e}")
            raise
    
    @staticmethod
    def obtener_pronostico_extendido(nombre_ciudad: str, dias: int = 3) -> Optional[PronosticoExtendido]:
        """
        Obtiene el clima actual Y el pronóstico para los próximos días.
        
        Args:
            nombre_ciudad: Nombre de la ciudad
            dias: Número de días a pronosticar (1-3 recomendado)
            
        Returns:
            PronosticoExtendido con clima actual y pronóstico, o None si hay error
            
        Raises:
            TypeError: Si el nombre_ciudad no es un string
            ValueError: Si el nombre_ciudad está vacío o no se encuentra
        """
        
        # Validar entrada
        if not isinstance(nombre_ciudad, str):
            raise TypeError(f"El nombre de la ciudad debe ser string, recibió {type(nombre_ciudad).__name__}")
        
        if not nombre_ciudad.strip():
            raise ValueError("El nombre de la ciudad no puede estar vacío")
        
        if not isinstance(dias, int) or dias < 1 or dias > 16:
            raise ValueError("El número de días debe ser entre 1 y 16")
        
        try:
            # Paso 1: Obtener coordenadas
            logger.info(f"Buscando coordenadas para: {nombre_ciudad}")
            datos_ubicacion = GeocodingAPI.obtener_coordenadas(nombre_ciudad)
            
            if not datos_ubicacion:
                logger.warning(f"Ciudad no encontrada: {nombre_ciudad}")
                raise ValueError(f"No se encontró la ciudad: {nombre_ciudad}")
            
            # Crear objeto Ubicacion
            ubicacion = Ubicacion(
                nombre=datos_ubicacion.get("name"),
                pais=datos_ubicacion.get("country"),
                latitud=datos_ubicacion.get("latitude"),
                longitud=datos_ubicacion.get("longitude")
            )
            
            logger.info(f"Ubicación encontrada: {ubicacion}")
            
            # Paso 2: Obtener clima actual
            logger.info(f"Obteniendo clima actual para {ubicacion}")
            datos_clima_actual = WeatherAPI.obtener_clima_actual(ubicacion.latitud, ubicacion.longitud)
            
            if not datos_clima_actual:
                logger.error(f"No se pudo obtener el clima actual para {ubicacion}")
                raise ValueError(f"No se pudo obtener el clima actual para {ubicacion}")
            
            # Crear objeto Clima actual
            clima_actual = Clima(
                temperatura=datos_clima_actual.get("temperature_2m"),
                velocidad_viento=datos_clima_actual.get("wind_speed_10m"),
                codigo_clima=datos_clima_actual.get("weather_code")
            )
            
            logger.info(f"Clima actual obtenido: {clima_actual}")
            
            # Paso 3: Obtener pronóstico
            logger.info(f"Obteniendo pronóstico para {dias} días")
            datos_pronostico = WeatherAPI.obtener_pronostico_dias(
                ubicacion.latitud, 
                ubicacion.longitud, 
                dias
            )
            
            if not datos_pronostico:
                logger.error(f"No se pudo obtener el pronóstico para {ubicacion}")
                raise ValueError(f"No se pudo obtener el pronóstico para {ubicacion}")
            
            # Crear lista de ClimaPronosticado
            pronostico_diario = []
            
            fechas = datos_pronostico.get("time", [])
            temp_max = datos_pronostico.get("temperature_2m_max", [])
            temp_min = datos_pronostico.get("temperature_2m_min", [])
            codigos_clima = datos_pronostico.get("weather_code", [])
            velocidades_viento = datos_pronostico.get("wind_speed_10m_max", [])
            prob_lluvia = datos_pronostico.get("precipitation_probability_max", [])
            
            for i in range(min(dias, len(fechas))):
                # Calcular temperatura promedio
                temp_promedio = (temp_max[i] + temp_min[i]) / 2 if i < len(temp_max) and i < len(temp_min) else 0
                
                clima_pronosticado = ClimaPronosticado(
                    fecha=fechas[i] if i < len(fechas) else "",
                    temperatura_maxima=temp_max[i] if i < len(temp_max) else 0,
                    temperatura_minima=temp_min[i] if i < len(temp_min) else 0,
                    temperatura_promedio=temp_promedio,
                    velocidad_viento_maxima=velocidades_viento[i] if i < len(velocidades_viento) else 0,
                    codigo_clima_diurno=codigos_clima[i] if i < len(codigos_clima) else 0,
                    probabilidad_lluvia=prob_lluvia[i] if i < len(prob_lluvia) else 0
                )
                
                pronostico_diario.append(clima_pronosticado)
            
            logger.info(f"Pronóstico obtenido para {len(pronostico_diario)} días")
            
            # Paso 4: Retornar pronóstico extendido
            pronostico_extendido = PronosticoExtendido(
                ubicacion=ubicacion,
                clima_actual=clima_actual,
                pronostico_diario=pronostico_diario
            )
            
            return pronostico_extendido
            
        except (TypeError, ValueError) as e:
            logger.error(f"Error de validación: {e}")
            raise
        except Exception as e:
            logger.error(f"Error inesperado al obtener pronóstico: {e}")
            raise