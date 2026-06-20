from modelos.productos import Producto               ## Aquí busca dentro de la carpeta modelos el archivo productos.py, de ese archivo importa la clase Producto 
from modelos.cliente import Cliente                  ## Aquí busca dentro de la carpeta modelos el archivo cliente.py, de ese archivo importa la clase Cliente
from servicios.restaurante import Restaurante        ## Aquí busca dentro de la carpeta servicios el archivo restaurante.py, de ese archivo importa la clase Restaurante

def main():
    # Crear restaurante
    restaurante = Restaurante("Sabor de casa")

    # Crear productos
    producto1 = Producto("Pizza Margarita", 8.50, "Plato")
    producto2 = Producto("Coca-Cola", 1.50, "Bebida")

    # Agregar productos al restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)

    # Crear clientes
    cliente1 = Cliente("Ana Pérez", "0991234567")
    cliente2 = Cliente("Carlos Gómez", "0987654321")

    # Registrar clientes
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # Clientes hacen los pedidos
    cliente1.agregar_pedido(producto1)
    cliente2.agregar_pedido(producto2)

    # Mostrar menú y clientes
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()