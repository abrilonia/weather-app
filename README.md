## Aplicación del Clima ☁️

Una aplicación en Python que consulta el clima actual y pronósticos de 3 días para cualquier ciudad del mundo usando las APIs de Open-Meteo.

## 📋 Descripción del Proyecto

Esta aplicación permite a los usuarios:
- Buscar ciudades por nombre
- Obtener el clima actual (temperatura, velocidad del viento, condición meteorológica)
- Ver pronósticos de hasta 3 días adelante
- Manejar errores comunes como ciudad no encontrada, timeouts y problemas de conexión
- Contiene pruebas unitarias y de integración para comprobar funcionamiento correcto de la app

## 🧱 Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

weather_app/
├── weather_app/                # Código fuente principal
│   ├── __init__.py
│   ├── api.py                 # Manejo de llamadas a la API
│   ├── main.py                # Punto de entrada de la aplicación
│   ├── models.py              # Modelos de datos
│   ├── service.py             # Lógica de negocio
│   └── ui.py                  # Interfaz de usuario (CLI)
│
├── tests/                     # Pruebas automatizadas
│   ├── __init__.py
│   ├── test_api.py
│   ├── test_service.py
│   └── test_service_extended.py
│
├── requirements.txt           # Dependencias del proyecto
├── README.md                  # Documentación principal

## 🚀 Requisitos Previos

Antes de clonar y ejecutar el proyecto, asegúrate de tener instalado:

- **Python 3.8 o superior** — [Descargar aquí](https://www.python.org/downloads/)
- **pip** (gestor de paquetes de Python, viene incluido con Python)
- **Git** — [Descargar aquí](https://git-scm.com/)

Para verificar que tienes Python y pip instalados, ejecuta en la terminal:

```bash
python --version
pip --version
```
```cmd
python --version
```
---

## 🧪 Crear Entorno Virtual (Recomendado)

```cmd
python -m venv venv
venv\Scripts\activate
```

```PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

```macOS/Linus
python3 -m venv venv
source venv/bin/activate
```

**Instalar las Dependencias**
pip install -r requirements.txt

---

## 💻 Uso de la Aplicación

Al iniciar la aplicación, se te solicitará la siguiente información:

### 🏙️ Nombre de la ciudad
Ingresa el nombre de la ciudad que deseas consultar.  
Ejemplos: `Madrid`, `Buenos Aires`

### 🔎 Tipo de consulta
Selecciona una de las siguientes opciones:

- `1` → Ver solo el clima actual  
- `2` → Ver el pronóstico de los próximos 3 días  

---

## 📊 Información Mostrada

### Clima actual
- Temperatura en grados Celsius (°C)  
- Velocidad del viento en km/h  
- Código WMO de la condición meteorológica  

### Pronóstico (3 días)
- Día y fecha
- Temperatura máxima y mínima en grados Celsius
- Velocidad del viento en km/h   
- Precipitación diaria
- Código WMO de la condición meteorológica 

### Consulta de ciudad que no existe
-Se indica al usuario que no hay una coincidencia para la ciduad ingresada

---

## 🚪 Salida

Para cerrar la aplicación, escribe:

`salir`

cuando se te solicite ingresar la ciudad.

## 🧪 Ejecución de Tests

Este proyecto incluye pruebas automatizadas para validar el correcto funcionamiento de la aplicación.

Asegúrate de tener el entorno virtual activado y las dependencias instaladas.

Luego ejecuta:

pytest test/ -v

---

## 📁 Estructura de Tests (Sugerida)

Los tests se encuentran en una carpeta dedicada:

tests/

---

## ⚠️ Notas

- Verifica que `pytest` esté instalado (incluido en `requirements.txt`)  
- Si no está instalado, puedes agregarlo como dependencia del proyecto  
- Ejecuta los tests desde la raíz del proyecto  


