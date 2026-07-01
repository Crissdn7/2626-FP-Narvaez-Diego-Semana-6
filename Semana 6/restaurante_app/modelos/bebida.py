from modelos.producto import producto

class bebida(producto):
    def __init__(self, nombre, precio, volumen_ml):
        super().__init__(nombre, precio)
        self.volumen_ml = volumen_ml

    def mostrar_informacion(self):
        return f"[bebida] {self.nombre} - Precio: ${self.obtener_precio():.2f} - Volumen: {self.volumen_ml} ml"