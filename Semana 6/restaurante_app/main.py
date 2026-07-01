from modelos.platillo import platillo
from modelos.bebida import bebida
from servicios.restaurante import restaurante

def main():
    mi_restaurante = restaurante()

    p1 = platillo("Pollo Frito", 15.00, 800)
    p2 = platillo("Hamburguesa", 5.00, 300)
    b1 = bebida("Coca Cola", 2.50, 500)
    b2 = bebida("Batido de Mango", 1.50, 400)

    mi_restaurante.agregar_producto(p1)
    mi_restaurante.agregar_producto(p2)
    mi_restaurante.agregar_producto(b1)
    mi_restaurante.agregar_producto(b2)

    mi_restaurante.mostrar_menu()

    print("Probando validación de precio:")
    p1.cambiar_precio(-5)
    print(f"Precio actual de {p1.nombre}: ${p1.obtener_precio():.2f}")

if __name__ == "__main__":
    main()