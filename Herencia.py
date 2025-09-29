# Metodo de Herencia
# CLASE PADRE
class Figura:
    def __init__(self, nombre, borde, color):
        self.nombre = nombre
        self.borde = borde
        self.color = color
    def mostrar_datos(self):
        return f"""Datos de la figura:
        nombre = {self.nombre}
        borde = {self.borde}
        color = {self.color}
     """
    
# CLASE HIJA
class Cuadrado(Figura):
    def __init__(self, nombre, borde, color, lado):
        super().__init__(nombre, borde, color)
        self.lado = lado

    def mostrar_datos(self):
     return f"""Datos del cuadrado:
        nombre = {self.nombre}
        borde = {self.borde}
        color = {self.color}
        lado = {self.lado}
    """

# OBJETIVOS
figura1 = Figura("Circulo", "no tiene", "azul")
cuadrado1 = Cuadrado("Cuadrado", "si tiene cuenta con 4 lados", "Verde","10 cm")


print(figura1.mostrar_datos())
print(cuadrado1.mostrar_datos())
