class Cliente:
    def __init__(self, nombre, telefono): ## Definimos los atributos para la clase cliente 
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []

    def agregar_pedido(self, producto):
        self.pedidos.append(producto)  ## Agregamos el ".append" para que la información nueva que se recoja del cliente se pueda ir añadiendo a la lista

    def __str__(self):
        pedidos_str = ", ".join([p.nombre for p in self.pedidos]) if self.pedidos else "Sin pedidos"  ## Al utilizar ", ".join une los nombres en una sola cadena separado por comas, dando como resultado "Pizza Margarita, Coca Cola"
        return f"Cliente: {self.nombre} | Tel: {self.telefono} | Pedidos: {pedidos_str}"