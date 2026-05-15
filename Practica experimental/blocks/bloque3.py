def run_exercise_1():
    a: int = 20
    b: int = 4
    
    print("Ejercicio 1: Operadores Aritméticos")
    print(f"Suma: {a} + {b} = {a + b}")
    print(f"Resta: {a} - {b} = {a - b}")
    print(f"Multiplicación: {a} * {b} = {a * b}")
    print(f"División: {a} / {b} = {a / b}")
    print(f"División entera: {a} // {b} = {a // b}")
    print(f"Módulo (residuo): {a} % {b} = {a % b}")
    print(f"Potencia: {a} ** {b} = {a ** b}")

def run_exercise_2():
   a: list = [1, 2, 3]
   b: list = [1, 2, 3]
   
   print("Ejercicio 2: Operadores de Comparación")
   print(a==b)
   print(a is b)

def run_exercise_3():
    result = 2 + 1 * 2 % 2 + (2**1) // 2
    
    print("Jerarquía de Operadores")
    print(f"Expression: 2 + 1 * 2 % 2 + (2**1) // 2")
    print(f"Resultado: {result}")
    print("Orden de Evaluación: Paréntesis/Potencia -> Multiplicación/Módulo -> División Entera -> Suma")

def run_practice_exercise_3():
    net_energy = (100 - 20) * 2 // 4 + 52

    print("Ejercicio de Práctica: Cálculo de Energía Neta")
    print(f"Fórmula: (100 - 20) * 2 // 4 + 52")
    print(f"Resultado: {net_energy}")

options_bloque_3 = {
    "1": ("Ejercicio 1", run_exercise_1),
    "2": ("Ejercicio 2", run_exercise_2),
    "3": ("Ejercicio 3", run_exercise_3),
    "4": ("Ejercicio de Práctica (3)", run_practice_exercise_3)
}