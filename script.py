# --- Módulo script.py ---

class Tarea:
    # Representa una tarea con descripción y estado de completada.
    def __init__(self, descripcion, completada=False):
        # Inicializa una tarea.
        # Parámetros:
        #   descripcion (str): Texto descriptivo de la tarea.
        #   completada (bool): Estado inicial de la tarea (False por defecto).
        # Retorna:
        #   None
        self.descripcion = descripcion
        self.completada = completada

    def marcar_completada(self):
        # Marca la tarea como completada.
        # Parámetros:
        #   None
        # Retorna:
        #   None
        self.completada = True

    def __str__(self):
        # Representación en texto de la tarea.
        # Parámetros:
        #   None
        # Retorna:
        #   str: Descripción de la tarea con su estado (✔️ o ❌).
        estado = "✔️" if self.completada else "❌"
        return f"{self.descripcion} - {estado}"


class GestorTareas:
    # Gestiona una lista de tareas, permitiendo agregarlas, mostrarlas y actualizarlas.
    def __init__(self, tareas_iniciales=None):
        # Inicializa el gestor de tareas.
        # Parámetros:
        #   tareas_iniciales (list[dict], opcional): Lista de tareas en formato diccionario.
        # Retorna:
        #   None
        self.tareas = []
        if tareas_iniciales:
            for t in tareas_iniciales:
                self.tareas.append(Tarea(t["descripcion"], t["completada"]))

    def agregar_tarea(self, descripcion):
        # Agrega una nueva tarea a la lista.
        # Parámetros:
        #   descripcion (str): Texto descriptivo de la tarea.
        # Retorna:
        #   None
        self.tareas.append(Tarea(descripcion))
        print("Tarea agregada correctamente.")

    def mostrar_tareas(self):
        # Muestra todas las tareas registradas.
        # Parámetros:
        #   None
        # Retorna:
        #   str: Texto con todas las tareas y su estado.
        if not self.tareas:
            return "No hay tareas registradas."
        return "\n".join([f"{i}. {tarea}" for i, tarea in enumerate(self.tareas)])

    def marcar_completada(self, posicion):
        # Manejo de errores con try-except
        try:
            self.tareas[posicion].marcar_completada()
            return True
        except IndexError:
            print("Error: La posición ingresada no existe.")
            return False

    def contar_tareas_pendientes(self, indice=0):
        # Cuenta de forma recursiva las tareas pendientes.
        # Parámetros:
        #   indice (int): Índice actual en la lista (por defecto 0).
        # Retorna:
        #   int: Número total de tareas pendientes.
        if indice == len(self.tareas):
            return 0
        if not self.tareas[indice].completada:
            return 1 + self.contar_tareas_pendientes(indice + 1)
        return self.contar_tareas_pendientes(indice + 1)


def obtener_tareas():
    # Inicializa una lista de ejemplo con tareas.
    # Parámetros:
    #   None
    # Retorna:
    #   list[dict]: Lista de tareas con 'descripcion' y 'completada'.
    return [
        {"descripcion": "Comprar pan", "completada": False},
        {"descripcion": "Hacer ejercicio", "completada": False},
        {"descripcion": "Leer un libro", "completada": True}
    ]
import json  # Importación de librería externa

def guardar_tareas(tareas, archivo="tareas.json"):
    # Convierte la lista de tareas en JSON y la guarda en un archivo
    with open(archivo, "w") as f:
        json.dump(tareas, f)

def cargar_tareas(archivo="tareas.json"):
    # Carga las tareas desde un archivo JSON si existe
    try:
        with open(archivo, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
