from utils.menu_handler import MenuHandler
from blocks.bloque0 import options_bloque_0
from blocks.bloque1 import options_bloque_1
from blocks.bloque2 import options_bloque_2
from blocks.bloque3 import options_bloque_3
from blocks.bloque4 import options_bloque_4
from blocks.bloque5 import options_bloque_5
from blocks.bloque6 import options_bloque_6
from blocks.bloque7 import options_bloque_7

def main() -> None:
    main_options = {
        "1": ("Bloque 0: Introducción a POO", lambda: MenuHandler("Bloque 0 Menú", options_bloque_0).display()),
        "2": ("Bloque 1: Constructor __init__", lambda: MenuHandler("Bloque 1 Menú", options_bloque_1).display()),
        "3": ("Bloque 2: Variables y tipos de datos", lambda: MenuHandler("Bloque 2 Menú", options_bloque_2).display()),
        "4": ("Bloque 3: Operadores", lambda: MenuHandler("Bloque 3 Menú", options_bloque_3).display()),
        "5": ("Bloque 4: Entrada y salidade datos", lambda: MenuHandler("Bloque 4 Menú", options_bloque_4).display()),
        "6": ("Bloque 5: Condicionales", lambda: MenuHandler("Bloque 5 Menú", options_bloque_5).display()),
        "7": ("Bloque 6: Bucles", lambda: MenuHandler("Bloque 6 Menú", options_bloque_6).display()),
        "8": ("Bloque 7: Funciones", lambda: MenuHandler("Bloque 7 Menú", options_bloque_7).display()),
    }

    main_menu = MenuHandler("Menú General - Práctica experimental", main_options)
    main_menu.display()

if __name__ == "__main__":
    main()