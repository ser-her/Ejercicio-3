# Clase Coche
class Coche:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = 0
    
    def acelerar(self, velocidad):
        self.velocidad += velocidad
        print(f"Acelerando... Velocidad actual: {self.velocidad} km/h")
    
    def frenar(self, velocidad):
        self.velocidad -= velocidad
        if self.velocidad < 0:
            self.velocidad = 0
        print(f"Frenando... Velocidad actual: {self.velocidad} km/h")
    
    def mostrar_info(self):
        print(f"\n--- Información del Coche ---")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Velocidad actual: {self.velocidad} km/h")


