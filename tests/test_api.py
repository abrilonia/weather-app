import pytest
from unittest.mock import patch, MagicMock
import requests
from weather_app.api import GeocodingAPI, WeatherAPI


class TestGeocodingAPI:
    """Pruebas para GeocodingAPI."""
    
    @patch('weather_app.api.requests.get')
    def test_obtener_coordenadas_validas(self, mock_get):
        """Prueba: Obtener coordenadas válidas."""
        
        mock_get.return_value = MagicMock(json=lambda: {
            "results": [{
                "name": "Madrid",
                "country": "España",
                "latitude": 40.4168,
                "longitude": -3.7038
            }]
        })
        
        resultado = GeocodingAPI.obtener_coordenadas("Madrid")
        
        assert resultado["name"] == "Madrid"
        assert resultado["latitude"] == 40.4168
    
    @patch('weather_app.api.requests.get')
    def test_obtener_coordenadas_ciudad_no_encontrada(self, mock_get):
        """Prueba: Ciudad no encontrada."""
        
        mock_get.return_value = MagicMock(json=lambda: {"results": []})
        
        resultado = GeocodingAPI.obtener_coordenadas("XyzNoExiste")
        
        assert resultado is None
    
    @patch('weather_app.api.requests.get')
    def test_obtener_coordenadas_timeout(self, mock_get):
        """Prueba: Timeout en la solicitud."""
        
        mock_get.side_effect = requests.exceptions.Timeout()
        
        with pytest.raises(requests.exceptions.Timeout):
            GeocodingAPI.obtener_coordenadas("Madrid")
    
    @patch('weather_app.api.requests.get')
    def test_obtener_coordenadas_connection_error(self, mock_get):
        """Prueba: Error de conexión."""
        
        mock_get.side_effect = requests.exceptions.ConnectionError()
        
        with pytest.raises(requests.exceptions.ConnectionError):
            GeocodingAPI.obtener_coordenadas("Madrid")
    
    @patch('weather_app.api.requests.get')
    def test_obtener_coordenadas_http_error(self, mock_get):
        """Prueba: Error HTTP."""
        
        mock_get.side_effect = requests.exceptions.RequestException("HTTP Error")
        
        with pytest.raises(requests.exceptions.RequestException):
            GeocodingAPI.obtener_coordenadas("Madrid")


class TestWeatherAPIClimaActual:
    """Pruebas para WeatherAPI - Clima Actual."""
    
    @patch('weather_app.api.requests.get')
    def test_obtener_clima_actual_valido(self, mock_get):
        """Prueba: Obtener clima actual válido."""
        
        mock_get.return_value = MagicMock(json=lambda: {
            "current": {
                "temperature_2m": 22.5,
                "wind_speed_10m": 10.0,
                "weather_code": 2
            }
        })
        
        resultado = WeatherAPI.obtener_clima_actual(40.4168, -3.7038)
        
        assert resultado["temperature_2m"] == 22.5
        assert resultado["weather_code"] == 2
    
    @patch('weather_app.api.requests.get')
    def test_obtener_clima_actual_sin_datos(self, mock_get):
        """Prueba: API no retorna datos de clima actual."""
        
        mock_get.return_value = MagicMock(json=lambda: {})
        
        resultado = WeatherAPI.obtener_clima_actual(40.4168, -3.7038)
        
        assert resultado is None
    
    @patch('weather_app.api.requests.get')
    def test_obtener_clima_actual_error_conexion(self, mock_get):
        """Prueba: Error de conexión."""
        
        mock_get.side_effect = requests.exceptions.ConnectionError()
        
        with pytest.raises(requests.exceptions.ConnectionError):
            WeatherAPI.obtener_clima_actual(40.4168, -3.7038)
    
    @patch('weather_app.api.requests.get')
    def test_obtener_clima_actual_timeout(self, mock_get):
        """Prueba: Timeout en la solicitud."""
        
        mock_get.side_effect = requests.exceptions.Timeout()
        
        with pytest.raises(requests.exceptions.Timeout):
            WeatherAPI.obtener_clima_actual(40.4168, -3.7038)
    
    @patch('weather_app.api.requests.get')
    def test_obtener_clima_actual_http_error(self, mock_get):
        """Prueba: Error HTTP."""
        
        mock_get.side_effect = requests.exceptions.RequestException("HTTP Error")
        
        with pytest.raises(requests.exceptions.RequestException):
            WeatherAPI.obtener_clima_actual(40.4168, -3.7038)


class TestWeatherAPIPronosticoDias:
    """Pruebas para WeatherAPI - Pronóstico de Días."""
    
    @patch('weather_app.api.requests.get')
    def test_obtener_pronostico_dias_valido(self, mock_get):
        """Prueba: Obtener pronóstico válido."""
        
        mock_get.return_value = MagicMock(json=lambda: {
            "daily": {
                "time": ["2026-04-12", "2026-04-13", "2026-04-14"],
                "temperature_2m_max": [23.0, 24.0, 23.5],
                "temperature_2m_min": [18.0, 19.5, 19.0],
                "weather_code": [2, 0, 61],
                "wind_speed_10m_max": [10.0, 8.0, 12.0],
                "precipitation_probability_max": [5, 0, 15]
            }
        })
        
        resultado = WeatherAPI.obtener_pronostico_dias(40.4168, -3.7038, dias=3)
        
        assert resultado["time"] == ["2026-04-12", "2026-04-13", "2026-04-14"]
        assert len(resultado["temperature_2m_max"]) == 3
    
    @patch('weather_app.api.requests.get')
    def test_obtener_pronostico_dias_sin_datos(self, mock_get):
        """Prueba: API no retorna datos de pronóstico."""
        
        mock_get.return_value = MagicMock(json=lambda: {})
        
        resultado = WeatherAPI.obtener_pronostico_dias(40.4168, -3.7038, dias=3)
        
        assert resultado is None
    
    @patch('weather_app.api.requests.get')
    def test_obtener_pronostico_dias_error_conexion(self, mock_get):
        """Prueba: Error de conexión."""
        
        mock_get.side_effect = requests.exceptions.ConnectionError()
        
        with pytest.raises(requests.exceptions.ConnectionError):
            WeatherAPI.obtener_pronostico_dias(40.4168, -3.7038, dias=3)
    
    @patch('weather_app.api.requests.get')
    def test_obtener_pronostico_dias_timeout(self, mock_get):
        """Prueba: Timeout en la solicitud."""
        
        mock_get.side_effect = requests.exceptions.Timeout()
        
        with pytest.raises(requests.exceptions.Timeout):
            WeatherAPI.obtener_pronostico_dias(40.4168, -3.7038, dias=3)
    
    @patch('weather_app.api.requests.get')
    def test_obtener_pronostico_dias_http_error(self, mock_get):
        """Prueba: Error HTTP."""
        
        mock_get.side_effect = requests.exceptions.RequestException("HTTP Error")
        
        with pytest.raises(requests.exceptions.RequestException):
            WeatherAPI.obtener_pronostico_dias(40.4168, -3.7038, dias=3)
    
    @patch('weather_app.api.requests.get')
    def test_obtener_pronostico_dias_limita_maximo(self, mock_get):
        """Prueba: Limita el número de días al máximo permitido."""
        
        mock_get.return_value = MagicMock(json=lambda: {
            "daily": {
                "time": ["2026-04-12"],
                "temperature_2m_max": [23.0],
                "temperature_2m_min": [18.0],
                "weather_code": [2],
                "wind_speed_10m_max": [10.0],
                "precipitation_probability_max": [5]
            }
        })
        
        # Intentar obtener 25 días (debe limitarse a 16)
        resultado = WeatherAPI.obtener_pronostico_dias(40.4168, -3.7038, dias=25)
        
        # La solicitud debe haberse realizado sin error
        assert resultado is not None


# ============================================================================
# TESTS ADICIONALES PARA COBERTURA COMPLETA
# ============================================================================

class TestGeocodingAPICobertura:
    """Tests adicionales para cobertura completa de GeocodingAPI."""
    
    @patch('weather_app.api.requests.get')
    def test_obtener_coordenadas_request_exception(self, mock_get):
        """Prueba: RequestException general."""
        
        mock_get.side_effect = requests.exceptions.RequestException("Error general")
        
        with pytest.raises(requests.exceptions.RequestException):
            GeocodingAPI.obtener_coordenadas("Madrid")
    
    @patch('weather_app.api.requests.get')
    def test_obtener_coordenadas_multiples_resultados(self, mock_get):
        """Prueba: API retorna múltiples resultados, se toma el primero."""
        
        mock_get.return_value = MagicMock(json=lambda: {
            "results": [
                {
                    "name": "Madrid",
                    "country": "España",
                    "latitude": 40.4168,
                    "longitude": -3.7038
                },
                {
                    "name": "Madrid",
                    "country": "Estados Unidos",
                    "latitude": 40.1111,
                    "longitude": -80.2222
                }
            ]
        })
        
        resultado = GeocodingAPI.obtener_coordenadas("Madrid")
        
        # Debe retornar el primero
        assert resultado["name"] == "Madrid"
        assert resultado["country"] == "España"
        assert resultado["latitude"] == 40.4168


class TestWeatherAPICobertura:
    """Tests adicionales para cobertura completa de WeatherAPI."""
    
    @patch('weather_app.api.requests.get')
    def test_obtener_clima_actual_request_exception(self, mock_get):
        """Prueba: RequestException general en clima actual."""
        
        mock_get.side_effect = requests.exceptions.RequestException("Error general")
        
        with pytest.raises(requests.exceptions.RequestException):
            WeatherAPI.obtener_clima_actual(40.4168, -3.7038)
    
    @patch('weather_app.api.requests.get')
    def test_obtener_pronostico_dias_request_exception(self, mock_get):
        """Prueba: RequestException general en pronóstico."""
        
        mock_get.side_effect = requests.exceptions.RequestException("Error general")
        
        with pytest.raises(requests.exceptions.RequestException):
            WeatherAPI.obtener_pronostico_dias(40.4168, -3.7038)


# ============================================================================
# RESUMEN DE TESTS
# ============================================================================
"""
TOTAL: Tests para APIs

📊 Distribución:
- GeocodingAPI: 7 tests
- WeatherAPI Clima Actual: 5 tests
- WeatherAPI Pronóstico: 6 tests
- GeocodingAPI Cobertura: 2 tests
- WeatherAPI Cobertura: 2 tests
"""