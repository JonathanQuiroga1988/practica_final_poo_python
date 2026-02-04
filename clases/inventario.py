class Inventario:
    def __init__(self):
        self.lista_de_productos = []

    def agregar_producto(self, producto):
        self.lista_de_productos.append(producto)

    def actualizar_inventario(self, producto, cantidad):
        for prod in self.lista_de_productos:
            if prod.nombre == producto.nombre:
                prod.actualizar_cantidad(cantidad)
    
    def registrar_producto(self):
        from clases.producto import Producto
        nombre = input("Ingrese el nombre del producto: ")
        categoria = input("Ingrese la categoría del producto: ")
        cantidad = int(input("Ingrese la cantidad del producto: "))
        precio = float(input("Ingrese el precio del producto: "))
        producto = Producto(nombre, categoria, precio, cantidad)
        self.agregar_producto(producto)
        return producto
    
    def generar_alerta(self, umbral_minimo):
        alertas = [prod.nombre for prod in self.lista_de_productos if prod.cantidad < umbral_minimo]
        return f"Productos por debajo del umbral mínimo: {', '.join(alertas)}" if alertas else "No hay productos por debajo del umbral mínimo."