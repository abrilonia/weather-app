import pytest
from unittest.mock import patch, MagicMock
from weather_app.service import ClimaCiudadService
from weather_app.models import PronosticoExtendido, ClimaPronosticado


class TestPronosticoExtendido:
    """Pruebas para el servicio de pronóstico extendido."""
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.WeatherAPI.obtener_pronostico_dias')
    def test_obtener_pronostico_extendido_valido(self, mock_pronostico, mock_clima, mock_geocoding):
        """Prueba: Obtener pronóstico extendido válido."""
        
        mock_geocoding.return_value = {
            "name": "Madrid",
            "country": "España",
            "latitude": 40.4168,
            "longitude": -3.7038
        }
        
        mock_clima.return_value = {
            "temperature_2m": 22.5,
            "wind_speed_10m": 10.0,
            "weather_code": 2
        }
        
        mock_pronostico.return_value = {
            "time": ["2026-04-12", "2026-04-13", "2026-04-14"],
            "temperature_2m_max": [23.0, 24.0, 23.5],
            "temperature_2m_min": [18.0, 19.5, 19.0],
            "weather_code": [2, 0, 61],
            "wind_speed_10m_max": [10.0, 8.0, 12.0],
            "precipitation_probability_max": [5, 0, 15]
        }
        
        resultado = ClimaCiudadService.obtener_pronostico_extendido("Madrid", dias=3)
        
        assert resultado is not None
        assert isinstance(resultado, PronosticoExtendido)
        assert resultado.ubicacion.nombre == "Madrid"
        assert resultado.clima_actual.temperatura == 22.5
        assert len(resultado.pronostico_diario) == 3
        assert all(isinstance(p, ClimaPronosticado) for p in resultado.pronostico_diario)
    
    def test_obtener_pronostico_dias_invalido(self):
        """Prueba: Número de días inválido."""
        
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_pronostico_extendido("Madrid", dias=20)
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_obtener_pronostico_ciudad_no_encontrada(self, mock_geocoding):
        """Prueba: Ciudad no encontrada en pronóstico."""
        
        mock_geocoding.return_value = None
        
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_pronostico_extendido("XyzNoExiste")


class TestClimaPronosticadoFormato:
    """Pruebas para el formato de fecha en ClimaPronosticado."""
    
    def test_formato_fecha_valida(self):
        """Prueba: Formato correcto de fecha con día de la semana."""
        
        clima = ClimaPronosticado(
            fecha="2026-04-13",  # Lunes
            temperatura_maxima=24.0,
            temperatura_minima=19.5,
            temperatura_promedio=21.75,
            velocidad_viento_maxima=8.0,
            codigo_clima_diurno=0,
            probabilidad_lluvia=0.0
        )
        
        fecha_formateada = clima.obtener_fecha_formateada()
        
        # Verificar que contiene el día de la semana
        assert "Lunes" in fecha_formateada or "Monday" in fecha_formateada
        # Verificar que contiene la fecha en formato DD/MM
        assert "13/04" in fecha_formateada
    
    def test_formato_fecha_invalida(self):
        """Prueba: Manejo de fecha inválida."""
        
        clima = ClimaPronosticado(
            fecha="fecha-invalida",
            temperatura_maxima=24.0,
            temperatura_minima=19.5,
            temperatura_promedio=21.75,
            velocidad_viento_maxima=8.0,
            codigo_clima_diurno=0,
            probabilidad_lluvia=0.0
        )
        
        fecha_formateada = clima.obtener_fecha_formateada()
        
        # Debe retornar la fecha original si hay error
        assert fecha_formateada == "fecha-invalida"
    
    def test_str_incluye_fecha_formateada(self):
        """Prueba: El __str__ incluye la fecha formateada."""
        
        clima = ClimaPronosticado(
            fecha="2026-04-12",  # Domingo
            temperatura_maxima=23.0,
            temperatura_minima=18.0,
            temperatura_promedio=20.5,
            velocidad_viento_maxima=10.0,
            codigo_clima_diurno=2,
            probabilidad_lluvia=5.0
        )
        
        str_resultado = str(clima)
        
        # Verificar que el string contiene información formateada
        assert "Máx: 23.0°C" in str_resultado
        assert "Mín: 18.0°C" in str_resultado
        assert "Viento: 10.0 km/h" in str_resultado
        assert "Lluvia: 5.0%" in str_resultado
        assert "Parcialmente nublado" in str_resultado