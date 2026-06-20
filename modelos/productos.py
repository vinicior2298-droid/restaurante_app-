class Producto:
    def __init__(self, nombre, precio, tipo): ## Definimos los atributos para la clase producto
        self.nombre = nombre
        self.precio = precio
        self.tipo = tipo  # Asiganamos el tipo de productos ejemplo: "Plato", "Bebida"

    def actualizar_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    def __str__(self): ## Aplicamos este método para definir como se va a mostrar nuestro objeto
        return f"{self.tipo}: {self.nombre} - ${self.precio:.2f}"