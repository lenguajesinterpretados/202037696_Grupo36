"""Consulta del sensor MPU6050 (Keyner Ramirez). Diccionario anidado corregido."""

registro_mpu = {
    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": "0xFF", "sampling_rate": 1000},
    "0x3D": {"register_name": "ACCEL_YOUT_L", "bit_mask": "0xE0", "sampling_rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": "0x00 / 0x40", "sampling_rate": 100},
}

MAX_CONSULTAS = 3


def mostrar(direccion, info):
    print(f" Registro encontrado: {direccion}")
    print(f" - Nombre: {info.get('register_name')}")
    print(f" - Máscara bits: {info.get('bit_mask')}")
    print(f" - Frecuencia: {info.get('sampling_rate')} Hz")


def buscar(entrada):
    """Busca por dirección o por nombre, sin distinguir mayúsculas."""
    for direccion, info in registro_mpu.items():
        if (entrada.lower() == direccion.lower()
                or entrada.lower() == info.get("register_name", "").lower()):
            return direccion, info
    return None, None


def main():
    print("=== SISTEMA DE CONSULTA - SENSOR MPU6050 ===")
    for intento in range(1, MAX_CONSULTAS + 1):
        print(f"\n[Intento {intento} de {MAX_CONSULTAS}]")
        entrada = input("Dirección (ej. 0x3B), nombre (ej. ACCEL_XOUT_H) o 'salir': ").strip()

        if entrada.lower() == "salir":
            print("Saliendo del sistema...")
            break
        if entrada == "":
            print("Error: La entrada no puede estar vacía.")
            continue

        direccion, info = buscar(entrada)
        if info is None:
            print(f" ERROR: El registro '{entrada}' no existe en el mapa de memoria.")
        else:
            mostrar(direccion, info)

    print("\n FIN DEL SCRIPT")


if __name__ == "__main__":
    main()
