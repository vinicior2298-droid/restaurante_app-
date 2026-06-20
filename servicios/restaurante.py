from modelos.productos import Producto ## Aquí llamamos al código que se encuentra en la carpeta llamada productos.py
from modelos.cliente import Cliente    ## Aquí llamamos al código que se encuentra en la carpeta llamada cliente.py

class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre           ## Aquí se guarda el nombre del restaurante en un atributo interno 
        self.productos = []            ## Aquí se inicia una lista vacía para almacenar los productos que se registren en el restaurante
        self.clientes = []             ## Aquí se inicia una lista vacía para almacenar los clientes registrados en el restaurante
        

    def agregar_producto(self, producto):
        self.productos.append(producto)          ## Aquí se añade un nuevo producto al menú del restaurante

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)             ## Aquí se añade un nuevo cliente al sistema del restaurante

    def mostrar_menu(self):
        print(f"\n Menú del Restaurante {self.nombre}")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print(f"\n Clientes registrados en {self.nombre}")
        for cliente in self.clientes:
            print(cliente)