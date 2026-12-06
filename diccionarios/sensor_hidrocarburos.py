"""
Consulta segura de registros Modbus del TUF-2000M (Semana 9).
 
Busca en el diccionario anidado corregido usando dict.get(), sin lanzar
KeyError, y limita el ciclo de búsqueda con controles numéricos.
"""
 
# ---------------------------------------------------------------------------
# Controles numéricos (evitan ciclos y entradas sin límite)
# ---------------------------------------------------------------------------
MAX_CONSULTAS = 10        # máximo de iteraciones del ciclo de búsqueda
MAX_LONGITUD = 30         # máximo de caracteres aceptados por entrada
MAX_DIRECCION = 0xFFFF    # los registros Modbus son de 16 bits
 
# ---------------------------------------------------------------------------
# Diccionario anidado corregido (Paso 3): clave única -> sub-claves ordenadas
# ---------------------------------------------------------------------------
modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1,  "modbus_type": "Holding"},
    "0x03": {"unit": "m/s",  "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3",   "multiplier": 1.0,  "modbus_type": "Holding"},
}
 
# Nombres de registro (según la tabla del manual) -> dirección
ALIAS = {
    "flow rate": "0x01",
    "caudal": "0x01",
    "energy flow rate": "0x03",
    "positive accumulator": "0x09",
    "acumulador": "0x09",
}
 
CAMPOS = ("unit", "multiplier", "modbus_type")   # orden de presentación
ETIQUETAS = {"unit": "Unidad", "multiplier": "Multiplicador", "modbus_type": "Tipo Modbus"}
SALIDAS = ("salir", "q", "exit")
 
 
def normalizar_clave(texto):
    """Convierte la entrada en una clave del diccionario, o None si no es válida."""
    texto = texto.strip().lower()
    clave_alias = ALIAS.get(texto)          # ¿es un nombre de registro?
    if clave_alias is not None:
        return clave_alias
    try:
        valor = int(texto, 16)              # acepta "0x01", "0X1", "1", "0x0001"
    except ValueError:
        return None
    if not 0 <= valor <= MAX_DIRECCION:     # control numérico del rango
        return None
    return f"0x{valor:02x}"
 
 
def mostrar(clave, registro):
    """Imprime las especificaciones del registro en orden fijo."""
    print(f"\n  Registro {clave}")
    print("  " + "-" * 30)
    for campo in CAMPOS:
        print(f"  {ETIQUETAS[campo]:<14}: {registro.get(campo, 'N/D')}")
    print()
 
 
def main():
    print("=== Consulta de registros TUF-2000M ===")
    print("Escriba una dirección hexadecimal (0x01) o un nombre (flow rate).")
    print(f"Comandos: 'listar' muestra las direcciones, 'salir' termina. "
          f"Máximo {MAX_CONSULTAS} consultas.\n")
 
    for consulta in range(1, MAX_CONSULTAS + 1):    # ciclo acotado
        try:
            entrada = input(f"[{consulta}/{MAX_CONSULTAS}] Registro: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida.")
            break
 
        if len(entrada) > MAX_LONGITUD:
            print(f"  Entrada demasiado larga (máximo {MAX_LONGITUD} caracteres).\n")
            continue
        if entrada.lower() in SALIDAS:
            print("Fin de la consulta.")
            break
        if entrada.lower() == "listar":
            print("  Registros disponibles:", ", ".join(modbus_tuf), "\n")
            continue
 
        clave = normalizar_clave(entrada)
        if clave is None:
            print("  Entrada no válida: use hexadecimal (0x01) o un nombre conocido.\n")
            continue
 
        registro = modbus_tuf.get(clave)            # método seguro: no lanza KeyError
        if registro is None:
            print(f"  El registro {clave} no existe en el mapa.\n")
            continue
 
        mostrar(clave, registro)
    else:
        print(f"Se alcanzó el límite de {MAX_CONSULTAS} consultas. Programa finalizado.")
 
 
if __name__ == "__main__":
    main()
