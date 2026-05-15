class Product:
    def __init__(self, code, name, price):
        if price < 0: raise ValueError("El precio no puede ser negativo")
        self.code = code
        self.name = name
        self.price = price

class SensorSolar:
    def __init__(self, id_sensor, celsius_temperature):
        if celsius_temperature < -273.15:
            raise ValueError(f"Temperatura {celsius_temperature}°C imposible.")
        self.id_sensor = id_sensor
        self.celsius_temperature = celsius_temperature

class Student:
    def __init__(self, name: str, grades: list=None):
        if not name: raise ValueError("El nombre es obligatorio")
        self.name = name
        self.grades = grades if grades is not None else []

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            name=data.get("name"), 
            grades=data.get("grades")
    )

class ChargePoint:
    def __init__(self, id_station, kwh_consumed=None):
        if not id_station: raise ValueError("ID de estación vacío")
        self.id_station = id_station
        self.kwh_consumed = kwh_consumed if kwh_consumed is not None else []

class ElectricVehicle:
    def __init__(self, plate: str, battery_level: int):
        if not plate:
            raise ValueError("El campo de placa no puede estar vacío.")
        if not (0 <= battery_level <= 100):
            raise ValueError(f"Nivel de batería inválido: {battery_level}%. Debe estar entre 0 y 100.")
        self.plate = plate
        self.battery_level = battery_level

    @classmethod
    def from_api_data(cls, data: dict):
        return cls(
            plate=data.get("plate"),
            battery_level=data.get("battery_level")
        )
    
def run_product_exercise_1_and_2():
    p1 = Product("P001", "Laptop", 900)
    p2 = Product("P002", "Smartphone", 500)
    print(f"Producto: {p1.name} - ${p1.price}")
    print(f"Producto: {p2.name} - ${p2.price}")

def run_sensor_solar_practice():
    try:
        sensor = SensorSolar("SN-001", 25.5)
        print(f"Sensor {sensor.id_sensor} marca {sensor.celsius_temperature}°C")
    except ValueError as e:
        print(e)

    try:
        sensor = SensorSolar("SN-999", -300.0)
    except ValueError as e:
        print(f"Fallo en la creación: {e}")

def run_exercise_3():
    print("Prueba de Lista vacía")
    s1 = Student("Anthony")
    print(f"Estudiante: {s1.name}, Notas: {s1.grades}")
    
    s2 = Student("Ashlee", [95, 88, 92])
    print(f"Estudiante: {s2.name}, Notas: {s2.grades}")

def run_solar_charging_practice():
    station = ChargePoint("Carga-Sur", [12.3, 12.4, 8, 1])
    print(f"Estación {station.id_station}: {len(station.kwh_consumed)} registros.")

    station2 = ChargePoint ("Carga-Norte")
    print(f"Estación {station2.id_station}: {len(station2.kwh_consumed)} registros.")

def run_exercise_4():
    student_data = {"name": "Anthony", "grades": [90, 85, 100]}
    new_student = Student.from_dict(student_data)
    print(f"Estudiante cargado como diccionario: {new_student.name} con notas {new_student.grades}")
    
def run_ev_practice_exercise_4():
    print("Simulando datos de API para vehículo eléctrico")
    api_payload = {"plate": "SOLAR-2026", "battery_level": 85}
    
    try:
        ev = ElectricVehicle.from_api_data(api_payload)
        print(f"Vehiculo registrado correctamente:")
        print(f"Placa: {ev.plate} | Batería: {ev.battery_level}%")
    except ValueError as e:
        print(f"Error al registrar el vehículo: {e}")

# Opciones para el MenuHandler
options_bloque_1 = {
    "1": ("Ejercicio Producto (1 y 2)", run_product_exercise_1_and_2),
    "2": ("Sensor de temperatura (Prática de ejercicio 1 y 2)", run_sensor_solar_practice),
    "3": ("Ejercicio 3", run_exercise_3),
    "4": ("Punto de Carga Solar (Práctica de ejercicio 3)", run_solar_charging_practice),
    "5": ("Ejercicio 4. Agregar un @classmethod", run_exercise_4),
    "6": ("Práctica de ejercicio 4: Vehículo Eléctrico", run_ev_practice_exercise_4),
}