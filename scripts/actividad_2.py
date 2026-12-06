def control_autoclave(temperatura):
    sistema_activo = True
    tiempo_simulado = 0

    while sistema_activo and tiempo_simulado < 30:
        tiempo_simulado += 1
        print(f"--- Minuto {tiempo_simulado} ---")

        if temperatura > 130:
            print(f"ALERTA CRÍTICA: Parada de emergencia. Temperatura: {temperatura} °C")
            sistema_activo = False
        elif temperatura < 115:
            print(f"Estado: Calentando autoclave. Temperatura: {temperatura} °C")
            temperatura += 2
        elif 115 <= temperatura <= 121:
            print(f"Estado: Fase estable de esterilización. Temperatura: {temperatura} °C")
            temperatura += 1
        else:
            print(f"Estado: Enfriamiento activo. Temperatura: {temperatura} °C")
            temperatura -= 3
    return temperatura


if __name__ == "__main__":
    t = float(input("Ingrese la temperatura inicial del autoclave (°C): "))
    control_autoclave(t)
