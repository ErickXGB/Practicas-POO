def run_exercise_1():
    name = input("Ingrese su nombre:")
    age = int(input("Ingrese su edad:"))
    
    print(f"Hola {name}, tienes {age} años")

def run_exercise_2():
    num1 = float(input("Ingrese el primer número:"))
    num2 = float(input("Ingrese el segundo número:"))
    
    sum = num1 + num2
    prom = sum // 2
    print(f"La suma de {num1} y {num2} es: {sum} y su promedio es: {prom}")

def run_exercise_3():
    num1 = input("Ingrese un número:")

    print("Ejemplo de concatenación")
    print("El número ingresado es: " + num1 + "5")

options_bloque_4 = {
    "1": ("Ejercicio 1: Entrada de datos", run_exercise_1),
    "2": ("Ejercicio 2: Suma y promedio de dos números", run_exercise_2),
    "3": ("Ejercicio 3: Concatenación de cadenas", run_exercise_3)
}