from sistema import SistemaNumerix


def mostrar_menu():
    print()
    print("=" * 42)
    print("      TORNEO DE SUDOKU - NUMERIX")
    print("=" * 42)
    print("1. Cargar archivo de sudokus")
    print("2. Cargar archivo de jugadores")
    print("3. Cargar archivo de intentos")
    print("4. Validar y calificar intentos")
    print("5. Generar Reporte: Resumen por Sudoku")
    print("6. Generar Reporte: Rendimiento por Jugador")
    print("7. Generar Reporte: Top 10 Mejores Tiempos")
    print("8. Salir")
    print("=" * 42)


def main():
    sistema = SistemaNumerix()

    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ruta = input(
                "Ingrese la ruta del archivo sudokus.lfp: "
            )

            sistema.cargar_sudokus(ruta)

        elif opcion == "2":
            ruta = input(
                "Ingrese la ruta del archivo jugadores.lfp: "
            )

            sistema.cargar_jugadores(ruta)

        elif opcion == "3":
            ruta = input(
                "Ingrese la ruta del archivo intentos.lfp: "
            )

            sistema.cargar_intentos(ruta)

        elif opcion == "4":
            sistema.validar_todos_los_intentos()

        elif opcion == "5":
            sistema.generar_reporte_sudokus()

        elif opcion == "6":
            sistema.generar_reporte_jugadores()

        elif opcion == "7":
            sistema.generar_reporte_top_10()

        elif opcion == "8":
            print()
            print("Saliendo del sistema...")
            print("Gracias por utilizar Numerix.")
            break

        else:
            print()
            print("Opción inválida.")
            print("Seleccione una opción entre 1 y 8.")


if __name__ == "__main__":
    main()