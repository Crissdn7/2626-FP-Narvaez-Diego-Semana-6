from modelos.producto import producto

class platillo(producto):
    def __init__(self, nombre, precio, calorias):
        super().__init__(nombre, precio)
        self.calorias = calorias

    def mostrar_informacion(self):
        return f"[platillo] {self.nombre} - Precio: ${self.obtener_precio():.2f} - Calorías: {self.calorias} kcal"