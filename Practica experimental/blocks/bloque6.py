def run_exercise_1():
    counter = 1

    while counter <= 10:
        print(counter)
        counter += 1

def run_exercise_2():
    fruit_list = ["pera", "manzana", "banana", "uva"]
    
    for index, fruit in enumerate(fruit_list):
        print(f"{index}: {fruit}")

def run_exercise_3():
    even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
    
    print(f"Cuadrados de números pares (1-10): {even_squares}")

options_bloque_6 = {
    "1": ("Ejercicio 1: Contador", run_exercise_1),
    "2": ("Ejercicio 2: Lista de frutas", run_exercise_2),
    "3": ("Ejercicio 3: Cuadrados de números pares", run_exercise_3),
}