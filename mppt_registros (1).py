"""Consulta segura del mapa de registros - Escenario 5 (Phocos MPPT).

Tarea 3 - Lenguajes Interpretados (202037696).
Cada direccion es una clave unica y sus parametros son sub-claves.
"""

MAX_CONSULTAS = 5

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def convertir_a_clave(texto):
    """Convierte lo que escribe el usuario en una clave del diccionario."""
    texto = texto.strip().lower()
    # Si empieza por 0x lo tratamos como direccion hexadecimal
    if texto.startswith("0x"):
        try:
            numero = int(texto, 16)
        except ValueError:
            return None
        return f"0x{numero:02x}"
    # Si no, lo tratamos como nombre de registro
    return texto


def buscar_registro(clave):
    """Busca primero por direccion (con .get) y luego por nombre."""
    datos = mppt_phocos.get(clave)
    if datos is not None:
        return clave, datos
    for direccion, datos in mppt_phocos.items():
        if datos.get("hardware_source", "").lower() == clave:
            return direccion, datos
    return None, None


def mostrar_registro(direccion, datos):
    """Imprime las especificaciones del registro en orden."""
    print()
    print(f"  Registro {direccion}")
    print("  " + "-" * 30)
    print(f"  Fuente de hardware : {datos.get('hardware_source', 'N/D')}")
    print(f"  Valor máximo seguro: {datos.get('max_safe_value', 'N/D')}")
    print(f"  Bandera del sistema: {datos.get('system_flag', 'N/D')}")
    print()


def main():
    """Ciclo de consultas limitado por MAX_CONSULTAS."""
    print("Escriba una dirección (0x10) o un nombre (pv_array). "
          "'salir' termina.")
    for consulta in range(1, MAX_CONSULTAS + 1):
        entrada = input(f"[{consulta}/{MAX_CONSULTAS}] Registro: ")
        if entrada.strip().lower() == "salir":
            break
        direccion, datos = buscar_registro(convertir_a_clave(entrada))
        if datos is None:
            print(f"  El registro '{entrada.strip()}' no existe en el mapa.\n")
            continue
        mostrar_registro(direccion, datos)
    else:
        print(f"Se alcanzó el límite de {MAX_CONSULTAS} consultas. "
              "Programa finalizado.")


if __name__ == "__main__":
    main()
