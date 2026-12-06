"""Diccionario de registros del sensor BME680 (Escenario 1)."""

mapa_bme680 = {
    "0x60": {"register_name": "Configuración de filtro", "status": True, "calib_val": 12, "limit": 100},
    "0x61": {"register_name": "Control de gas", "status": True, "calib_val": 55, "limit": 200},
    "0x62": {"register_name": "Datos de humedad", "status": False, "calib_val": 88, "limit": 90},
}

MAX_CONSULTAS = 5


def consultar_registro(consulta):
    consulta = consulta.strip().lower()
    datos = mapa_bme680.get(consulta)

    if datos is None:
        # Búsqueda por nombre del registro
        for direccion, info in mapa_bme680.items():
            if info["register_name"].lower() == consulta:
                consulta, datos = direccion, info
                break

    if datos:
        print(f"\nRegistro encontrado: {consulta}")
        print(f"Nombre del registro: {datos['register_name']}")
        for clave, valor in datos.items():
            if clave != "register_name":
                print(f"{clave.capitalize()}: {valor}")
    else:
        print("\nRegistro no encontrado. Verifique la dirección o el nombre del registro.")


def main():
    for _ in range(MAX_CONSULTAS):
        entrada = input("\nIngrese dirección (ej. 0x60) o nombre del registro ('salir' termina): ")
        if entrada.strip().lower() == "salir":
            break
        consultar_registro(entrada)


if __name__ == "__main__":
    main()
