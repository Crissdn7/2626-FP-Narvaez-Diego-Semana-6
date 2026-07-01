class restaurante:
    def __init__(self):
        self.menu = []

    def agregar_producto(self, producto):
        self.menu.append(producto)
        print(f"producto '{producto.nombre}' agregado al menú.")

    def mostrar_menu(self):
        print("\n--- Menú del restaurante ---")
        for producto in self.menu:
            print(producto.mostrar_informacion())
        print("----------------------------\n")