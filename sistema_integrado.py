"""
Sistema integrado - Grupo 36
Menú único que ejecuta los módulos de control (Tarea 2)
y las consultas de diccionarios (Tarea 3).

Estructura del repositorio:
  scripts/       -> scripts de control (Tarea 2)
  diccionarios/  -> diccionarios (Tarea 3)

Ejecución:
  python sistema_integrado.py
"""

import importlib.util
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def cargar(carpeta, archivo):
    """Carga un archivo .py por su ruta y devuelve el módulo."""
    ruta = os.path.join(BASE, carpeta, archivo)
    if not os.path.isfile(ruta):
        print(f"  No se encontró el archivo: {carpeta}/{archivo}")
        return None
    spec = importlib.util.spec_from_file_location(archivo[:-3], ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def leer_numero(mensaje, tipo=float):
    """Pide un número y reintenta hasta 3 veces si es inválido."""
    for _ in range(3):
        try:
            return tipo(input(mensaje))
        except ValueError:
            print("  Valor no numérico. Intente de nuevo.")
    return None


# ----------------------------------------------------------------------
# Tarea 2: scripts de control
# ----------------------------------------------------------------------
def ejecutar_tanque():
    m = cargar("scripts", "Tarea_2.py")
    if m:
        n = leer_numero("Nivel inicial del tanque (0-100): ", int)
        if n is not None:
            m.control_tanque(n)


def ejecutar_autoclave():
    m = cargar("scripts", "actividad_2.py")
    if m:
        t = leer_numero("Temperatura inicial del autoclave (°C): ", float)
        if t is not None:
            m.control_autoclave(t)


def ejecutar_presion():
    m = cargar("scripts", "escenario2_presion.py")
    if m:
        m.main()


def ejecutar_baterias():
    m = cargar("scripts", "escenario5_bateria.py")
    if m:
        v = leer_numero("Voltaje inicial del banco (V): ", float)
        if v is not None:
            m.control_baterias(v)


# ----------------------------------------------------------------------
# Tarea 3: diccionarios
# ----------------------------------------------------------------------
def ejecutar_phocos():
    m = cargar("diccionarios", "Tarea3_diccionario.py")
    if m:
        m.main()


def ejecutar_bme680():
    m = cargar("diccionarios", "bme680_registros.py")
    if m:
        m.main()


def ejecutar_mpu6050():
    m = cargar("diccionarios", "diccionario_anidado_keyner.py")
    if m:
        m.main()


def ejecutar_modbus():
    m = cargar("diccionarios", "sensor_hidrocarburos.py")
    if m:
        m.main()


# ----------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------
def listar(carpeta):
    ruta = os.path.join(BASE, carpeta)
    print(f"\nContenido de {carpeta}/:")
    if not os.path.isdir(ruta):
        print("  Carpeta no encontrada.")
        return
    for nombre in sorted(os.listdir(ruta)):
        print(" -", nombre)


# ----------------------------------------------------------------------
# Menú principal
# ----------------------------------------------------------------------
def main():
    opciones = {
        "1": ("Control de tanque hidroeléctrico", ejecutar_tanque),
        "2": ("Control de autoclave", ejecutar_autoclave),
        "3": ("Dosificación de presión (gas natural)", ejecutar_presion),
        "4": ("Gestión de voltaje en baterías", ejecutar_baterias),
        "5": ("Diccionario MPPT Phocos", ejecutar_phocos),
        "6": ("Diccionario BME680", ejecutar_bme680),
        "7": ("Diccionario MPU6050", ejecutar_mpu6050),
        "8": ("Diccionario Modbus TUF-2000M", ejecutar_modbus),
        "9": ("Listar scripts", lambda: listar("scripts")),
        "10": ("Listar diccionarios", lambda: listar("diccionarios")),
    }

    while True:
        print("\n=== SISTEMA INTEGRADO - GRUPO 36 ===")
        for k, (nombre, _) in opciones.items():
            print(f"{k}. {nombre}")
        print("0. Salir")

        eleccion = input("Opción: ").strip()
        if eleccion == "0":
            print("Fin del sistema.")
            break
        if eleccion in opciones:
            opciones[eleccion][1]()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
