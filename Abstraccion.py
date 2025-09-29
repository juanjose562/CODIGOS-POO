# Metodo de abstraccion
# Importacion de las librerias necesarias para elaborar las clases abstractas
from abc import ABC, abstractmethod

# Clase abstracta
class Vehiculo(ABC):
    @abstractmethod
    def __init__(self, nombre, color, marca, peso, año):
        self.nombre = nombre
        self.color = color
        self.marca = marca
        self.peso = peso
        self.año = año

    @abstractmethod
    def encender_vehiculo(self):
        pass

# implementacion del metodo abstracto
class Moto(Vehiculo):
    def __init__(self, nombre, color, marca, peso, año, encender):
        super().__init__(nombre, color, marca, peso, año)
        self.encender = encender

    def encender_vehiculo(self):
        return f"Montas a la moto y decides prenderlo, la moto: {self.encender}"

# Segunda implementacion del metodo abstracto
class Auto(Vehiculo):
    def __init__(self, nombre, color, marca, peso, año, encender):
        super().__init__(nombre, color, marca, peso, año)
        self.encender = encender

    def encender_vehiculo(self):
        return f"Entras al auto y decides prenderlo, el auto: {self.encender}"
    
# Objetos
moto1 = Moto("Ninja ZX-10R", "Verde", "Kawasaki","207 kg", 2024, "No prende")
auto1 = Auto("Huracán EVO", "Rojo", "Lamborghini", "1422 kg", 2023, "enciende")

print(moto1.encender_vehiculo())
print(auto1.encender_vehiculo())
