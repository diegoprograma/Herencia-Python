# Clase Padre 
class Vehiculo:
    def __init__(self, marca, año):
        self.marca = marca 
        self.año = año

    def detalles_vehiculo(self):
        print(f"Vehículo: {self.marca}, Año: {self.año}")

# Clase Hijo (Subclase)
class Coche(Vehiculo):
    def __init__(self, marca, año, modelo):
        super().__init__(marca, año)
        self.modelo = modelo

    def mostrar_modelo(self):
        print(f"El modelo específico es: {self.modelo}")

# Ejemplo de uso (Instancia de la clase) 
mi_moto = Coche("Suzuki", 2024, "Gixxer 150")
mi_moto.detalles_vehiculo()
mi_moto.mostrar_modelo()