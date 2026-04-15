from dataclasses import dataclass
from typing import Optional, List
from enum import Enum
from datetime import datetime


class CodigoClima(Enum):
    """Códigos de clima de Open-Meteo con sus descripciones."""
    
    CIELO_DESPEJADO = (0, "Cielo despejado")
    PRINCIPALMENTE_DESPEJADO = (1, "Principalmente despejado")
    PARCIALMENTE_NUBLADO = (2, "Parcialmente nublado")
    NUBLADO = (3, "Nublado")
    NIEBLA = (45, "Niebla")
    ESCARCHA = (48, "Escarcha")
    LLOVIZNA_LIGERA = (51, "Llovizna ligera")
    LLOVIZNA_MODERADA = (53, "Llovizna moderada")
    LLOVIZNA_DENSA = (55, "Llovizna densa")
    LLUVIA_LIGERA = (61, "Lluvia ligera")
    LLUVIA_MODERADA = (63, "Lluvia moderada")
    LLUVIA_FUERTE = (65, "Lluvia fuerte")
    NIEVE_LIGERA = (71, "Nieve ligera")
    NIEVE_MODERADA = (73, "Nieve moderada")
    NIEVE_FUERTE = (75, "Nieve fuerte")
    CHUBASCOS_LIGEROS = (80, "Chubascos ligeros")
    CHUBASCOS_MODERADOS = (81, "Chubascos moderados")
    CHUBASCOS_VIOLENTOS = (82, "Chubascos violentos")
    TORMENTA = (95, "Tormenta")
    TORMENTA_CON_GRANIZO = (96, "Tormenta con granizo")
    TORMENTA_FUERTE = (99, "Tormenta fuerte con granizo")
    
    def __init__(self, codigo: int, descripcion: str):
        self.codigo = codigo
        self.descripcion = descripcion
    
    @classmethod
    def obtener_descripcion(cls, codigo: int) -> str:
        """Obtiene la descripción de un código de clima."""
        for item in cls:
            if item.codigo == codigo:
                return item.descripcion
        return "Clima desconocido"


# Diccionario para traducir días de la semana al español
DIAS_SEMANA = {
    "Monday": "Lunes",
    "Tuesday": "Martes",
    "Wednesday": "Miércoles",
    "Thursday": "Jueves",
    "Friday": "Viernes",
    "Saturday": "Sábado",
    "Sunday": "Domingo"
}


@dataclass
class Ubicacion:
    """Modelo para representar una ubicación geográfica."""
    
    nombre: str
    pais: str
    latitud: float
    longitud: float
    
    def __str__(self) -> str:
        return f"{self.nombre}, {self.pais}"


@dataclass
class Clima:
    """Modelo para representar los datos del clima actual."""
    
    temperatura: float
    velocidad_viento: float
    codigo_clima: int
    
    @property
    def descripcion_clima(self) -> str:
        """Obtiene la descripción del código de clima."""
        return CodigoClima.obtener_descripcion(self.codigo_clima)
    
    def __str__(self) -> str:
        return f"Temperatura: {self.temperatura}°C | Viento: {self.velocidad_viento} km/h | {self.descripcion_clima}"


@dataclass
class ClimaPronosticado:
    """Modelo para representar datos del clima predicho para un día."""
    
    fecha: str  # Formato: YYYY-MM-DD
    temperatura_maxima: float
    temperatura_minima: float
    temperatura_promedio: float
    velocidad_viento_maxima: float
    codigo_clima_diurno: int
    probabilidad_lluvia: float  # Porcentaje
    
    @property
    def descripcion_clima(self) -> str:
        """Obtiene la descripción del código de clima."""
        return CodigoClima.obtener_descripcion(self.codigo_clima_diurno)
    
    def obtener_fecha_formateada(self) -> str:
        """
        Convierte la fecha YYYY-MM-DD a formato "Lunes 13/04"
        
        Args:
            Ninguno (usa self.fecha)
            
        Returns:
            String con formato "Día_Semana DD/MM"
        """
        try:
            # Parsear fecha en formato YYYY-MM-DD
            fecha_obj = datetime.strptime(self.fecha, "%Y-%m-%d")
            
            # Obtener nombre del día en español
            dia_semana_ingles = fecha_obj.strftime("%A")
            dia_semana_es = DIAS_SEMANA.get(dia_semana_ingles, dia_semana_ingles)
            
            # Formatear como "Lunes 13/04"
            fecha_formateada = fecha_obj.strftime(f"{dia_semana_es} %d/%m")
            
            return fecha_formateada
        
        except (ValueError, AttributeError):
            # Si hay error en el formato, retornar la fecha original
            return self.fecha
    
    def __str__(self) -> str:
        fecha_formateada = self.obtener_fecha_formateada()
        return (f"📅 {fecha_formateada} | "
                f"Máx: {self.temperatura_maxima}°C, Mín: {self.temperatura_minima}°C | "
                f"Viento: {self.velocidad_viento_maxima} km/h | "
                f"Lluvia: {self.probabilidad_lluvia}% | "
                f"{self.descripcion_clima}")


@dataclass
class PronosticoClima:
    """Modelo que combina ubicación y clima actual."""
    
    ubicacion: Ubicacion
    clima: Clima
    
    def __str__(self) -> str:
        return f"\n{'='*70}\n📍 {self.ubicacion}\n{self.clima}\n{'='*70}"


@dataclass
class PronosticoExtendido:
    """Modelo para pronóstico de múltiples días."""
    
    ubicacion: Ubicacion
    clima_actual: Clima
    pronostico_diario: List[ClimaPronosticado]  # Próximos 3 días
    
    def __str__(self) -> str:
        resultado = f"\n{'='*70}\n📍 {self.ubicacion}\n"
        resultado += f"🌡️  CLIMA ACTUAL:\n{self.clima_actual}\n\n"
        resultado += f"📅 PRONÓSTICO PRÓXIMOS 3 DÍAS:\n"
        resultado += f"{'-'*70}\n"
        
        for pronostico in self.pronostico_diario:
            resultado += f"{pronostico}\n"
        
        resultado += f"{'='*70}"
        return resultado