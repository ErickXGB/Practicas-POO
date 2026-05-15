def run_exercise_1():
    num = int(input("Ingrese un número:"))
    
    if num % 2 == 0:
        print(f"El número {num} es par.")
    else:
        print(f"El número {num} es impar.")

def run_exercise_2():
    grade = float(input("Ingrese su calificación:"))

    if grade >= 90:
        print("Su nota es A")
    elif grade >= 80:
        print("Su nota es B")
    elif grade >= 70:
        print("Su nota es C")
    elif grade >= 60:
        print("Su nota es D")
    else:
        print("Su nota es F")

def run_exercise_3():
    user = input("Ingrese su nombre de usuario:")
    password = input("Ingrese su contraseña:")

    if user == "admin" and password == "1234":
        print("Bienvenido")
    else:
        print("Acceso denegado")

options_bloque_5 = {
    "1": ("Ejercicio 1: Par o impar", run_exercise_1),
    "2": ("Ejercicio 2: Calificación", run_exercise_2),
    "3": ("Ejercicio 3: Autenticación de usuario", run_exercise_3)
}