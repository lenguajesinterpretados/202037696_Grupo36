"""
Sistema integrado - Grupo 36
Consolida los modulos de control (Tarea 2) y los diccionarios (Tarea 3).

Estructura del repositorio:
  scripts/       -> scripts de control (Tarea 2)
  diccionarios/  -> diccionarios (Tarea 3)
"""

import os

BASE = os.path.dirname(os.path.abspath(__file__))


def listar_modulos(carpeta, titulo):
    ruta = os.path.join(BASE, carpeta)
    print(f"\n=== {titulo} ({carpeta}/) ===")
    if not os.path.isdir(ruta):
        print("Carpeta no encontrada.")
        return
    for nombre in sorted(os.listdir(ruta)):
        print(" -", nombre)


def main():
    print("SISTEMA INTEGRADO - GRUPO 36")
    listar_modulos("scripts", "Scripts de control (Tarea 2)")
    listar_modulos("diccionarios", "Diccionarios (Tarea 3)")


if __name__ == "__main__":
    main()
