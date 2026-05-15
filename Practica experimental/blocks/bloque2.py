class StationReport:
    def display_system_info(self):
        firmware_version: str = "v2.0.26-Solar"     
        charge_levels: list = [20, 50, 80, 100]
        metadata: dict = {
            "id": "ST-01",
            "manager": "Anthony",
            "uptime": "99.9%"
        }
        
        print(f"Primer carácter del firmware: {firmware_version[0]} (este es el string)")
        print(f"Último nivel de carga: {charge_levels[-1]} (esta es la lista)")
        print(f"Manager: {metadata['manager']} (este es el diccionario)")

class VehicleDiagnostics:
    def run_diagnostics(self):
        dimensions: tuple = (4.5, 1.8, 1.6)
        checked_parts: set = {"Batería", "Frenos", "Neumáticos"}
        
        print("Diagnóstico de vehículo:")
        print(f"El vehículo es {dimensions[1]} metros de ancho")
        print(f"Partes revisadas: {checked_parts}")

def run_exercise_1_and_2():
    entero: int = 9
    flotante: float = 3.14
    cadena: str = "Hola, mundo" 
    booleano: bool = True
    
    lista: list = [1, 2, "Guía POO", 6.1, False]

    tupla: tuple = (42, "Python", 3.14)
    conjunto: set[int] = {1, 2, 3}
    diccionario: dict = {"nombre": "Alice", "edad": 30, "es_estudiante": False}

    print(f"Entero: {entero} (Tipo: {type(entero)})")
    print(f"Flotante: {flotante} (Tipo: {type(flotante)})")
    print(f"Cadena: '{cadena}' (Tipo: {type(cadena)})")
    print(f"Booleano: {booleano} (Tipo: {type(booleano)})")
    print(f"Lista: {lista} (Tipo: {type(lista)})")
    print(f"Tupla: {tupla} (Tipo: {type(tupla)})")
    print(f"Conjunto: {conjunto} (Tipo: {type(conjunto)})")
    print(f"Diccionario: {diccionario} (Tipo: {type(diccionario)})")
    print("\nAccediendo a elementos de la lista:")
    print(f"Primer elemento de la lista: {lista[0]}")
    print(f"Último elemento de la tupla: {lista[-1]}")
    print(f"Valores intermedios de la lista: {lista[1:4]}")

def run_report_practice():
    status_report = "STATUS:ACTIVE_TEMP:45C_LOAD:80%"
    
    status = status_report[7:13]
    temperature = status_report[19:22]
    
    print("Reporte de Estación de Carga:")
    print(f"Reporte completo: {status_report}")
    print(f"Estado extractado: {status}")
    print(f"Temperatura extraída: {temperature}")

def run_exercise_3():
    report = StationReport()
    report.display_system_info()

def run_diagnostics_practice():
    diagnostics = VehicleDiagnostics()
    diagnostics.run_diagnostics()

options_bloque_2 = {
    "1": ("Ejercicio 1 y 2", run_exercise_1_and_2),
    "2": ("Ejercicio de práctica: Procesamiento de reportes", run_report_practice),
    "3": ("Ejercicio 3", run_exercise_3),
    "4": ("Ejercicio de práctica: Diagnóstico de vehículo", run_diagnostics_practice)
}