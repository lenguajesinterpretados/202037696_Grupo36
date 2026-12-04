"""Escenario 2: dosificacion de presion en red de gas natural.

Transductor XMLP010BC71F (0-10 bar, salida 0-10 V).
Tarea 2 - Lenguajes Interpretados (202037696).
"""

UMBRAL_CRITICO = 6.0
UMBRAL_MINIMO = 2.0
UMBRAL_NOMINAL_MAX = 4.5
MAX_LECTURAS = 10
MAX_INTENTOS_ENTRADA = 3
INCREMENTO_INYECCION = 0.5
INCREMENTO_NOMINAL = 0.1
DECREMENTO_PURGA = 0.8


def leer_presion_inicial():
    """Pide la presion inicial; devuelve None tras 3 intentos invalidos."""
    for _ in range(MAX_INTENTOS_ENTRADA):
        texto = input("Ingrese la presión inicial de la red (Bar): ")
        try:
            return float(texto)
        except ValueError:
            print("Valor no numérico. Intente de nuevo.")
    return None


def reportar(lectura, mensaje, presion):
    """Imprime una linea de estado con el numero de lectura."""
    print(f"Lectura {lectura}: {mensaje}. Presión: {presion:.2f} Bar")


def ejecutar_ciclo(presion):
    """Ejecuta hasta MAX_LECTURAS lecturas y devuelve la presion final."""
    for lectura in range(1, MAX_LECTURAS + 1):
        if presion >= UMBRAL_CRITICO:
            reportar(lectura, "CRÍTICO: Ruptura inminente. Abortar", presion)
            break
        elif presion < UMBRAL_MINIMO:
            reportar(lectura, "Acción: Inyectando presión a la red", presion)
            presion += INCREMENTO_INYECCION
        elif UMBRAL_MINIMO <= presion <= UMBRAL_NOMINAL_MAX:
            reportar(lectura, "Acción: Flujo nominal estabilizado", presion)
            presion += INCREMENTO_NOMINAL
        else:
            reportar(lectura, "Acción: Purga de emergencia abierta", presion)
            presion -= DECREMENTO_PURGA
    return presion


def main():
    """Punto de entrada del script."""
    presion = leer_presion_inicial()
    if presion is None:
        print("Sin una presión válida no se puede iniciar el muestreo.")
        return
    presion = ejecutar_ciclo(presion)
    print(f"Fin del ciclo de muestreo. Presión final: {presion:.2f} Bar")


if __name__ == "__main__":
    main()
