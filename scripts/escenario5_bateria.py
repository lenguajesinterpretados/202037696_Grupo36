"""Escenario 5: Gestión de voltaje en banco de baterías (Karen Reyes).
Sensor: INA219
"""


def control_baterias(voltios, max_ciclos=20):
    chequeo_baterias = True
    ciclo = 0

    while chequeo_baterias and ciclo < max_ciclos:
        ciclo += 1

        if voltios > 30:
            print(f"[{ciclo}] PELIGRO: Sobretensión extrema. Fusible abierto. ({voltios:.1f} V)")
            chequeo_baterias = False
        elif voltios < 21:
            print(f"[{ciclo}] Protección: Desconexión de carga por descarga ({voltios:.1f} V)")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print(f"[{ciclo}] Protección: Sistema operativo en flotación ({voltios:.1f} V)")
            voltios += 0.2
        else:
            print(f"[{ciclo}] Protección: Disipador térmico activado ({voltios:.1f} V)")
            voltios -= 1.5
    return voltios


if __name__ == "__main__":
    control_baterias(24.0)
