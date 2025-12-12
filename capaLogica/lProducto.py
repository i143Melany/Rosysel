from capaDatos.dProducto import DProducto

class LProducto:
    def __init__(self):
        self.dProducto = DProducto()

    def mostrarProductos(self):
        return self.dProducto.mostrarProductos()

    def insertarProducto(self, producto: dict):
        self.dProducto.insertarProducto(producto)

    def actualizarProducto(self, producto: dict, proID: int):
        self.dProducto.actualizarProducto(producto, proID)

    def eliminarProducto(self, proID: int):
        self.dProducto.eliminarProducto(proID)

    def obtenerCategorias(self):
        return self.dProducto.obtenerCategorias()
