import logging
from weather_app.service import ClimaCiudadService

logger = logging.getLogger(__name__)


class InterfazClima:
    """Interfaz de línea de comandos para consultar el clima."""
    
    @staticmethod
    def mostrar_bienvenida():
        """Muestra un mensaje de bienvenida."""
        print("\n" + "="*70)
        print("🌤️  APLICACIÓN DE CONSULTA DE CLIMA")
        print("="*70)
    
    @staticmethod
    def solicitar_ciudad() -> str:
        """Solicita al usuario que ingrese el nombre de una ciudad."""
        while True:
            ciudad = input("\n📍 Ingresa el nombre de una ciudad (o 'salir' para terminar): ").strip()
            
            if ciudad.lower() == "salir":
                return None
            
            if ciudad:
                return ciudad
            
            print("❌ Por favor, ingresa un nombre válido.")
    
    @staticmethod
    def solicitar_tipo_pronostico() -> str:
        """Solicita al usuario si desea solo hoy o el pronóstico de 3 días."""
        print("\n" + "-"*70)
        print("¿Qué información deseas?")
        print("1️⃣  Solo el clima de hoy")
        print("2️⃣  Clima actual + Pronóstico de 3 días")
        print("-"*70)
        
        while True:
            opcion = input("\nSelecciona una opción (1 o 2): ").strip()
            
            if opcion in ["1", "2"]:
                return opcion
            
            print("❌ Por favor, selecciona una opción válida (1 o 2)")
    
    @staticmethod
    def mostrar_clima(pronostico):
        """Muestra el clima de forma formateada."""
        print(pronostico)
    
    @staticmethod
    def mostrar_error(mensaje_error: str):
        """Muestra un mensaje de error."""
        print(f"\n❌ Error: {mensaje_error}\n")
    
    @staticmethod
    def mostrar_pronostico_actual(opcion: str, ciudad: str):
        """Obtiene y muestra el pronóstico según la opción del usuario."""
        try:
            if opcion == "1":
                # Solo clima actual
                print(f"\n⏳ Obteniendo información del clima para {ciudad}...")
                pronostico = ClimaCiudadService.obtener_clima_ciudad(ciudad)
                InterfazClima.mostrar_clima(pronostico)
            
            else:  # opcion == "2"
                # Clima actual + pronóstico 3 días
                print(f"\n⏳ Obteniendo información del clima y pronóstico para {ciudad}...")
                pronostico = ClimaCiudadService.obtener_pronostico_extendido(ciudad, dias=3)
                InterfazClima.mostrar_clima(pronostico)
        
        except ValueError as e:
            InterfazClima.mostrar_error(str(e))
        except TypeError as e:
            InterfazClima.mostrar_error(f"Tipo de dato inválido: {str(e)}")
        except Exception as e:
            InterfazClima.mostrar_error(f"Error inesperado: {str(e)}")
    
    @classmethod
    def ejecutar(cls):
        """Ejecuta el flujo principal de la aplicación."""
        cls.mostrar_bienvenida()
        
        while True:
            try:
                # Paso 1: Solicitar ciudad
                ciudad = cls.solicitar_ciudad()
                
                if ciudad is None:
                    print("\n👋 ¡Hasta luego!\n")
                    break
                
                # Paso 2: Solicitar tipo de pronóstico
                opcion = cls.solicitar_tipo_pronostico()
                
                # Paso 3: Obtener y mostrar pronóstico
                cls.mostrar_pronostico_actual(opcion, ciudad)
                    
            except KeyboardInterrupt:
                print("\n\n👋 Aplicación interrumpida por el usuario.")
                break
            except Exception as e:
                cls.mostrar_error(f"Error inesperado: {str(e)}")