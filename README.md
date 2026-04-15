## Aplicación del Clima ☁️

Una aplicación en Python que consulta el clima actual y pronósticos de 3 días para cualquier ciudad del mundo usando las APIs de Open-Meteo.

## 📋 Descripción del Proyecto

Esta aplicación permite a los usuarios:
- Buscar ciudades por nombre
- Obtener el clima actual (temperatura, velocidad del viento, condición meteorológica)
- Ver pronósticos de hasta 3 días adelante
- Manejar errores comunes como ciudad no encontrada, timeouts y problemas de conexión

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
- Temperatura máxima y mínima  
- Precipitación diaria  

---

## 🚪 Salida

Para cerrar la aplicación, escribe:

`salir`

cuando se te solicite ingresar la ciudad.


