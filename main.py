from script import GestorTareas, obtener_tareas, guardar_tareas, cargar_tareas


def menu():
    gestor = GestorTareas(obtener_tareas())
    salir = False

    while not salir:
        print("\n--- MENÚ TO-DO LIST ---")
        print("1. Ver tareas")
        print("2. Agregar tarea")
        print("3. Marcar tarea como completada")
        print("4. Mostrar total de tareas pendientes")
        print("5. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            print(gestor.mostrar_tareas())
        elif opcion == "2":
            descripcion = input("Ingrese la descripción de la tarea: ")
            gestor.agregar_tarea(descripcion)
        elif opcion == "3":
            try:
                pos = int(input("Ingrese la posición de la tarea a completar: "))
                if gestor.marcar_completada(pos):
                    print("Tarea marcada como completada.")
            except ValueError:
                print("Error: Debe ingresar un número válido.")
        elif opcion == "4":
            pendientes = gestor.contar_tareas_pendientes()
            print(f"Total de tareas pendientes: {pendientes}")
        elif opcion == "5":
            salir = True
            print("Saliendo del programa...")
        else:
            print("Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu()

