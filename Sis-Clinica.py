# Clase Padre
class Animal:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def informacion_general(self):
        print(f"Nombre: {self.nombre}, Especie: {self.especie}")

# Clase Hijo
class Perro(Animal):
    def __init__(self, nombre, especie, raza):
        super().__init__(nombre, especie) 
        self.raza = raza

    def mostrar_raza(self):
        print(f"La raza de este perro es: {self.raza}")

# Ejemplo de uso
mi_mascota = Perro("Toby", "Canino", "Golden Retriever")
mi_mascota.informacion_general()
mi_mascota.mostrar_raza()