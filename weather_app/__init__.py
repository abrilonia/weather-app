"""
Weather App - Aplicación para consultar el clima de ciudades.
Soporta clima actual y pronósticos extendidos.
"""

__version__ = "2.0.0"
__author__ = "abrilonia"

from weather_app.service import ClimaCiudadService
from weather_app.models import (
    PronosticoClima, 
    PronosticoExtendido,
    Ubicacion, 
    Clima,
    ClimaPronosticado,
    CodigoClima
)

__all__ = [
    'ClimaCiudadService',
    'PronosticoClima',
    'PronosticoExtendido',
    'Ubicacion',
    'Clima',
    'ClimaPronosticado',
    'CodigoClima'
]