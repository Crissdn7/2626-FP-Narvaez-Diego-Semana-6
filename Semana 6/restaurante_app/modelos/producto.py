class producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.__precio = precio
        self.disponible = True

    def obtener_precio(self):
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(f"Error: El precio de {self.nombre} debe ser mayor a cero.")

    def mostrar_informacion(self):
        return f"producto: {self.nombre} | Precio: ${self.__precio:.2f}"