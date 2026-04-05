# Clase Padre
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre 
        self.edad = edad

    def presentarse(self):
        print(f"Soy {self.nombre} y tengo {self.edad} años.")

# Clase Hijo
class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        # super() llama al constructor de Persona
        super().__init__(nombre, edad)
        self.grado = grado # Atributo propio 

    def mostrar_grado(self):
        print(f"Estoy en el grado: {self.grado}")

# Ejemplo de uso
estudiante_ejemplo = Estudiante("Diego", 20, "6to Semestre")
estudiante_ejemplo.presentarse()   
estudiante_ejemplo.mostrar_grado() 