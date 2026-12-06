"""Tarea 2: Simulación de lógica de control de tanque hidroeléctrico."""


def control_tanque(nivel):
    monitoreo = True
    ciclo = 0

    print(f"\nNivel inicial: {nivel}%")
    print("-" * 40)

    while monitoreo and ciclo < 10:
        ciclo += 1

        if nivel == 0 or nivel == 100:
            print(f"[Ciclo {ciclo}] ERROR: Falla de lectura del sensor")
            monitoreo = False
            break
        elif nivel < 15:
            print(f"[Ciclo {ciclo}] Control: Bomba encendida - Nivel bajo ({nivel}%)")
            nivel += 5
        elif nivel <= 85:
            print(f"[Ciclo {ciclo}] Control: Operación hidráulica normal ({nivel}%)")
            nivel += 2
        else:
            print(f"[Ciclo {ciclo}] Control: Bomba apagada - Tanque lleno ({nivel}%)")
            nivel -= 4

    print("-" * 40)
    print("Fin del monitoreo")
    print(f"Nivel final: {nivel}%")
    return nivel


if __name__ == "__main__":
    n = int(input("Ingresa el nivel inicial del tanque (0-100): "))
    control_tanque(n)
