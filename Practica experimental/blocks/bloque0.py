class Person:
    def __init__(self, name, age):
        if not name: raise ValueError("El nombre no puede estar vacío")
        if age < 0: raise ValueError("La edad no puede ser negativa")
        self.name = name
        self.age = age

class Vehicle:
    def __init__(self, brand, model, color):
        if not brand or not model or not color:
            raise ValueError("Todos los campos del vehículo son obligatorios")
        self.brand = brand
        self.model = model
        self.color = color

def run_exercise_2():
    p1 = Person("Anthony", 20)
    p2 = Person("Ashlee", 20)
    p3 = Person("Ileana", 21)
    print(f"Personas creadas: {p1.name} con {p1.age} años; {p2.name} con {p2.age} años y {p3.name} con {p3.age} años")

def run_practice_exercise2():
    v1 = Vehicle("BMW", "E36", "Azul")
    v2 = Vehicle("Honda", "CR-V", "Negro")
    v3 = Vehicle("Suzuki", "Grand Vitara", "Gris")
    print(f"El {v1.brand} {v1.model} es de color {v1.color}")
    print(f"El {v2.brand} {v2.model} es de color {v2.color}")
    print(f"El {v3.brand} {v3.model} es de color {v3.color}")

# Opciones para el MenuHandler
options_bloque_0 = {
    "1": ("Crear Personas (Instancia de 3 objetos)", run_exercise_2),
    "2": ("Gestión de Vehículos (Práctica)", run_practice_exercise2),
}