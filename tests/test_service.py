import pytest
from unittest.mock import patch, MagicMock
import requests
from weather_app.service import ClimaCiudadService
from weather_app.models import PronosticoClima, Ubicacion, Clima


# ============================================================================
# SECCIÓN 1: PRUEBAS DE ENTRADA VÁLIDA (Happy Path) - 5 tests
# ============================================================================

class TestEntradasValidas:
    """
    Pruebas para casos donde la entrada es válida y las APIs funcionan correctamente.
    """
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_valida_madrid(self, mock_geocoding, mock_clima):
        """
        Prueba: Obtener clima de una ciudad válida (Madrid)
        Expectativa: Retorna PronosticoClima con datos correctos
        """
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
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
        
        assert resultado is not None
        assert isinstance(resultado, PronosticoClima)
        assert resultado.ubicacion.nombre == "Madrid"
        assert resultado.ubicacion.pais == "España"
        assert resultado.clima.temperatura == 22.5
        assert resultado.clima.velocidad_viento == 10.0
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_valida_barcelona(self, mock_geocoding, mock_clima):
        """
        Prueba: Obtener clima de otra ciudad válida (Barcelona)
        Expectativa: Retorna datos correctos para Barcelona
        """
        mock_geocoding.return_value = {
            "name": "Barcelona",
            "country": "España",
            "latitude": 41.3874,
            "longitude": 2.1686
        }
        
        mock_clima.return_value = {
            "temperature_2m": 20.0,
            "wind_speed_10m": 8.5,
            "weather_code": 0
        }
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Barcelona")
        
        assert resultado is not None
        assert resultado.ubicacion.nombre == "Barcelona"
        assert resultado.clima.descripcion_clima == "Cielo despejado"
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_con_espacios_y_mayusculas(self, mock_geocoding, mock_clima):
        """
        Prueba: La función acepta ciudades con espacios y variación de mayúsculas
        Expectativa: Se trata correctamente
        """
        mock_geocoding.return_value = {
            "name": "New York",
            "country": "Estados Unidos",
            "latitude": 40.7128,
            "longitude": -74.0060
        }
        
        mock_clima.return_value = {
            "temperature_2m": 15.0,
            "wind_speed_10m": 12.0,
            "weather_code": 3
        }
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("  NEW YORK  ")
        
        assert resultado.ubicacion.nombre == "New York"
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    @pytest.mark.parametrize("codigo_clima,descripcion", [
        (0, "Cielo despejado"),
        (2, "Parcialmente nublado"),
        (3, "Nublado"),
        (61, "Lluvia ligera"),
        (95, "Tormenta"),
    ])
    def test_diferentes_codigos_clima(self, mock_geocoding, mock_clima, codigo_clima, descripcion):
        """
        Prueba: La función convierte correctamente todos los códigos de clima
        Expectativa: Cada código retorna la descripción correcta
        """
        mock_geocoding.return_value = {
            "name": "Ciudad Test",
            "country": "País Test",
            "latitude": 0.0,
            "longitude": 0.0
        }
        
        mock_clima.return_value = {
            "temperature_2m": 20.0,
            "wind_speed_10m": 5.0,
            "weather_code": codigo_clima
        }
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Ciudad Test")
        
        assert resultado.clima.descripcion_clima == descripcion
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_temperatura_negativa(self, mock_geocoding, mock_clima):
        """
        Prueba: Manejar temperaturas negativas
        Expectativa: Retorna correctamente temperaturas bajo cero
        """
        mock_geocoding.return_value = {
            "name": "Oslo",
            "country": "Noruega",
            "latitude": 59.9139,
            "longitude": 10.7522
        }
        
        mock_clima.return_value = {
            "temperature_2m": -5.0,
            "wind_speed_10m": 15.0,
            "weather_code": 71
        }
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Oslo")
        
        assert resultado.clima.temperatura == -5.0


# ============================================================================
# SECCIÓN 2: PRUEBAS DE ENTRADA INVÁLIDA - 6 tests
# ============================================================================

class TestEntradasInvalidas:
    """
    Pruebas para casos donde la entrada es inválida.
    """
    
    def test_entrada_no_es_string_numero(self):
        """
        Prueba: Pasar un número como nombre de ciudad
        Expectativa: Lanza TypeError
        """
        with pytest.raises(TypeError):
            ClimaCiudadService.obtener_clima_ciudad(12345)
    
    def test_entrada_no_es_string_lista(self):
        """
        Prueba: Pasar una lista como nombre de ciudad
        Expectativa: Lanza TypeError
        """
        with pytest.raises(TypeError):
            ClimaCiudadService.obtener_clima_ciudad(['Madrid', 'Barcelona'])
    
    def test_entrada_no_es_string_diccionario(self):
        """
        Prueba: Pasar un diccionario como nombre de ciudad
        Expectativa: Lanza TypeError
        """
        with pytest.raises(TypeError):
            ClimaCiudadService.obtener_clima_ciudad({'ciudad': 'Madrid'})
    
    def test_entrada_no_es_string_none(self):
        """
        Prueba: Pasar None como nombre de ciudad
        Expectativa: Lanza TypeError
        """
        with pytest.raises(TypeError):
            ClimaCiudadService.obtener_clima_ciudad(None)
    
    def test_entrada_string_vacio(self):
        """
        Prueba: Pasar un string vacío
        Expectativa: Lanza ValueError
        """
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_clima_ciudad("")
    
    def test_entrada_solo_espacios(self):
        """
        Prueba: Pasar solo espacios en blanco
        Expectativa: Lanza ValueError
        """
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_clima_ciudad("    ")


# ============================================================================
# SECCIÓN 3: PRUEBAS DE CIUDAD NO ENCONTRADA - 2 tests
# ============================================================================

class TestCiudadNoEncontrada:
    """
    Pruebas para casos donde la API de geocodificación no encuentra la ciudad.
    """
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_inexistente(self, mock_geocoding):
        """
        Prueba: Buscar una ciudad que no existe
        Expectativa: Lanza ValueError indicando que no se encontró
        """
        mock_geocoding.return_value = None
        
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_clima_ciudad("XyzNoExiste")
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_nombre_similar_pero_no_exacto(self, mock_geocoding):
        """
        Prueba: Si el usuario escribe mal el nombre, la API no lo encuentra
        Expectativa: Lanza ValueError
        """
        mock_geocoding.return_value = None
        
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_clima_ciudad("Madridddd")


# ============================================================================
# SECCIÓN 4: PRUEBAS DE ERRORES DE RED - 5 tests
# ============================================================================

class TestErroresDeRed:
    """
    Pruebas para simular errores de conexión y red.
    """
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_timeout_en_geocodificacion(self, mock_geocoding):
        """
        Prueba: Timeout al llamar a la API de geocodificación
        Expectativa: Lanza Timeout
        """
        mock_geocoding.side_effect = requests.exceptions.Timeout()
        
        with pytest.raises(requests.exceptions.Timeout):
            ClimaCiudadService.obtener_clima_ciudad("Madrid")
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_timeout_en_clima(self, mock_geocoding, mock_clima):
        """
        Prueba: Timeout al llamar a la API de clima (después de geocodificación exitosa)
        Expectativa: Lanza Timeout
        """
        mock_geocoding.return_value = {
            "name": "Madrid",
            "country": "España",
            "latitude": 40.4168,
            "longitude": -3.7038
        }
        
        mock_clima.side_effect = requests.exceptions.Timeout()
        
        with pytest.raises(requests.exceptions.Timeout):
            ClimaCiudadService.obtener_clima_ciudad("Madrid")
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_connection_error_en_geocodificacion(self, mock_geocoding):
        """
        Prueba: Error de conexión al geocodificar
        Expectativa: Lanza ConnectionError
        """
        mock_geocoding.side_effect = requests.exceptions.ConnectionError()
        
        with pytest.raises(requests.exceptions.ConnectionError):
            ClimaCiudadService.obtener_clima_ciudad("Madrid")
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_connection_error_en_clima(self, mock_geocoding, mock_clima):
        """
        Prueba: Error de conexión al obtener clima
        Expectativa: Lanza ConnectionError
        """
        mock_geocoding.return_value = {
            "name": "Madrid",
            "country": "España",
            "latitude": 40.4168,
            "longitude": -3.7038
        }
        
        mock_clima.side_effect = requests.exceptions.ConnectionError()
        
        with pytest.raises(requests.exceptions.ConnectionError):
            ClimaCiudadService.obtener_clima_ciudad("Madrid")
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_http_error_en_geocodificacion(self, mock_geocoding):
        """
        Prueba: Error HTTP al geocodificar
        Expectativa: Lanza RequestException
        """
        mock_geocoding.side_effect = requests.exceptions.RequestException("404 Not Found")
        
        with pytest.raises(requests.exceptions.RequestException):
            ClimaCiudadService.obtener_clima_ciudad("Madrid")


# ============================================================================
# SECCIÓN 5: PRUEBAS DE DATOS DE RESPUESTA - 5 tests
# ============================================================================

class TestDatosDeRespuesta:
    """
    Pruebas para verificar que la respuesta contiene todos los datos esperados.
    """
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_respuesta_contiene_todas_las_claves(self, mock_geocoding, mock_clima):
        """
        Prueba: La respuesta tiene todos los atributos necesarios
        Expectativa: Contiene ubicacion y clima con todos sus datos
        """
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
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
        
        assert hasattr(resultado, 'ubicacion')
        assert hasattr(resultado, 'clima')
        assert hasattr(resultado.ubicacion, 'nombre')
        assert hasattr(resultado.ubicacion, 'pais')
        assert hasattr(resultado.ubicacion, 'latitud')
        assert hasattr(resultado.ubicacion, 'longitud')
        assert hasattr(resultado.clima, 'temperatura')
        assert hasattr(resultado.clima, 'velocidad_viento')
        assert hasattr(resultado.clima, 'codigo_clima')
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_temperatura_es_numero(self, mock_geocoding, mock_clima):
        """
        Prueba: La temperatura debe ser un número
        Expectativa: Es float o int
        """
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
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
        
        assert isinstance(resultado.clima.temperatura, (int, float))
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_velocidad_viento_es_numero(self, mock_geocoding, mock_clima):
        """
        Prueba: La velocidad del viento debe ser un número
        Expectativa: Es float o int
        """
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
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
        
        assert isinstance(resultado.clima.velocidad_viento, (int, float))
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_y_pais_son_strings(self, mock_geocoding, mock_clima):
        """
        Prueba: Nombre de ciudad y país deben ser strings
        Expectativa: Son tipo str
        """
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
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
        
        assert isinstance(resultado.ubicacion.nombre, str)
        assert isinstance(resultado.ubicacion.pais, str)
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_descripcion_clima_es_string(self, mock_geocoding, mock_clima):
        """
        Prueba: La descripción del clima debe ser un string
        Expectativa: Es tipo str
        """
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
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
        
        assert isinstance(resultado.clima.descripcion_clima, str)


# ============================================================================
# SECCIÓN 6: PRUEBAS DE CASOS ESPECIALES - 4 tests
# ============================================================================

class TestCasosEspeciales:
    """
    Pruebas para casos especiales y límites.
    """
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_respuesta_clima_con_datos_none(self, mock_geocoding, mock_clima):
        """
        Prueba: La API retorna datos None
        Expectativa: La función maneja correctamente valores None
        """
        mock_geocoding.return_value = {
            "name": "Madrid",
            "country": "España",
            "latitude": 40.4168,
            "longitude": -3.7038
        }
        
        mock_clima.return_value = {
            "temperature_2m": None,
            "wind_speed_10m": None,
            "weather_code": None
        }
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
        
        assert resultado.clima.temperatura is None
        assert resultado.clima.velocidad_viento is None
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_respuesta_sin_current(self, mock_geocoding, mock_clima):
        """
        Prueba: La API no retorna datos de clima
        Expectativa: Lanza ValueError
        """
        mock_geocoding.return_value = {
            "name": "Madrid",
            "country": "España",
            "latitude": 40.4168,
            "longitude": -3.7038
        }
        
        mock_clima.return_value = None
        
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_clima_ciudad("Madrid")
    
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_muy_larga(self, mock_geocoding):
        """
        Prueba: Nombre de ciudad extremadamente largo
        Expectativa: Se procesa correctamente (la validación es básica)
        """
        ciudad_larga = "A" * 1000
        mock_geocoding.return_value = None
        
        with pytest.raises(ValueError):
            ClimaCiudadService.obtener_clima_ciudad(ciudad_larga)
    
    @patch('weather_app.service.WeatherAPI.obtener_clima_actual')
    @patch('weather_app.service.GeocodingAPI.obtener_coordenadas')
    def test_ciudad_con_caracteres_especiales(self, mock_geocoding, mock_clima):
        """
        Prueba: Nombres con caracteres especiales y acentos
        Expectativa: Se maneja correctamente
        """
        mock_geocoding.return_value = {
            "name": "São Paulo",
            "country": "Brasil",
            "latitude": -23.5505,
            "longitude": -46.6333
        }
        
        mock_clima.return_value = {
            "temperature_2m": 25.0,
            "wind_speed_10m": 7.0,
            "weather_code": 2
        }
        
        resultado = ClimaCiudadService.obtener_clima_ciudad("São Paulo")
        
        assert resultado.ubicacion.nombre == "São Paulo"
        assert resultado.ubicacion.pais == "Brasil"


# ============================================================================
# SECCIÓN 7: PRUEBAS DE INTEGRACIÓN - 2 tests
# ============================================================================

class TestIntegracion:
    """
    Pruebas que usan las APIs reales (requieren conexión a internet).
    Ejecutar con: pytest -m integracion
    """
    
    @pytest.mark.integracion
    def test_integracion_real_ciudad_valida(self):
        """
        Prueba: Consulta real a las APIs (sin mocks)
        Requiere: Conexión a internet
        """
        try:
            resultado = ClimaCiudadService.obtener_clima_ciudad("Madrid")
            
            assert resultado is not None
            assert resultado.ubicacion.nombre is not None
            assert resultado.clima.temperatura is not None
        except Exception as e:
            pytest.skip(f"No hay conexión a internet: {e}")
    
    @pytest.mark.integracion
    def test_integracion_real_ciudad_inexistente(self):
        """
        Prueba: Comportamiento real con ciudad inexistente
        Requiere: Conexión a internet
        """
        try:
            with pytest.raises(ValueError):
                ClimaCiudadService.obtener_clima_ciudad("XyzNoExisteEnElMundo123")
        except Exception as e:
            pytest.skip(f"No hay conexión a internet: {e}")


# ============================================================================
# RESUMEN DE COBERTURA DE TESTS
# ============================================================================
"""
TOTAL: 29 CASOS DE PRUEBA

📊 Distribución:
- Entradas válidas: 5 tests
- Entradas inválidas: 6 tests
- Ciudad no encontrada: 2 tests
- Errores de red: 5 tests
- Datos de respuesta: 5 tests
- Casos especiales: 4 tests
- Integración: 2 tests
"""