import logging
from weather_app.ui import InterfazClima

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Función principal de la aplicación."""
    try:
        interfaz = InterfazClima()
        interfaz.ejecutar()
    except KeyboardInterrupt:
        print("\n\n👋 Aplicación interrumpida por el usuario.")
        logger.info("Aplicación terminada por el usuario")
    except Exception as e:
        logger.error(f"Error fatal en la aplicación: {e}")
        print(f"\n❌ Error fatal: {e}")


if __name__ == "__main__":
    main()