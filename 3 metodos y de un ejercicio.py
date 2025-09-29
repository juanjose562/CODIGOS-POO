class Vendedor:
    def __init__(self, nombre, apellido, edad, genero):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.genero = genero

    def __str__(self):
        return f"""CLASE: VENDEDOR
Atributos:
Nombre = {self.nombre}
Apellido = {self.apellido}
Edad = {self.edad}
Genero = {self.genero}

"""
    
    def __repr__(self):
        return f"""CLASE: VENDEDOR
Atributos:
Nombre = {self.nombre} (String) Not Null
Apellido = {self.apellido} (String) Not Null
Edad = {self.edad} (String) Not Null
Genero = {self.genero} (String) Not Null
"""
    
    def saludar(self):
        return f"Hola casero(a) soy su vendedor de confianza {self.nombre}"
    
vendedor1 = Vendedor("Pepe", "Quizpe", 42, "masculino")

print(str(vendedor1))
print(repr(vendedor1))
