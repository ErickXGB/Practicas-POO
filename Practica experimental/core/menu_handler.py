import os

class MenuHandler:
    def __init__(self, title: str, options: dict):
        self.title = title
        self.options = options

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def display(self) -> None:
        while True:
            self.clear_screen()
            print("=" * 40)
            print(f"{self.title.upper():^40}")
            print("=" * 40)
            
            for key, (description, _) in self.options.items():
                print(f" [{key}] {description}")
            
            print(" [0] Salir")
            print("-" * 40)
            
            choice = input("Eliga una opción: ").strip()
            
            if choice == "0":
                break
            
            if choice in self.options:
                description, function = self.options[choice]
                print(f"\n Ejecutanto {description}\n")
                try:
                    function()
                except Exception as e:
                    print(f"\n[!] Ha ocurrido un error: {e}")
                input("\nPresione ENTER para continuar...")
            else:
                print("\n[!] Opción invalida. Intenté de nuevo.")
                input("Presione ENTER para continuar...")