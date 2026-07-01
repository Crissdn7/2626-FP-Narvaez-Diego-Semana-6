# Proyecto: Sistema de Restaurante 

**Estudiante:** Diego Cristofer Narváez Alvarado

## Descripción del proyecto 
Este proyecto implementa un sistema modular para gestionar productos de un restaurante aplicando los principios de la Programación Orientada a Objetos (POO): herencia, encapsulación y polimorfismo.

## Estructura del Proyecto
- `modelos/`: Contiene las clases base y derivadas.
  - `producto.py`: Clase padre Producto.
  - `platillo.py`: Clase hija Platillo.
  - `bebida.py`: Clase hija Bebida.
- `servicios/`: Contiene clases de gestión.
  - `restaurante.py`: Clase Restaurante que gestiona la lista de productos.
- `main.py`: Punto de entrada del programa.

## Principios aplicados
- **Herencia**: Platillo y Bebida heredan de Producto.
- **Encapsulación**: El atributo __precio está protegido y se accede mediante métodos de acceso (obtener_precio, cambiar_precio).
- **Polimorfismo**: El método mostrar_informacion() está sobrescrito en las clases hijas para proporcionar detalles específicos.

## Reflexión
Al trabajar en este proyecto, me di cuenta de que la Programación Orientada a Objetos es mucho más útil de lo que parece al principio. Antes, para añadir un producto nuevo o cambiar un precio, seguramente habría tenido que reescribir todo el código, pero gracias a la herencia y la encapsulación, el programa ahora es mucho más ordenado y fácil de manejar. Entendí que usar clases no es solo para complicar el código, sino para que cada parte tenga su propia responsabilidad. Siento que este proyecto me ayudó a entender mejor cómo se organizan los sistemas reales y cómo un código bien estructurado me ahorra muchos dolores de cabeza a largo plazo.