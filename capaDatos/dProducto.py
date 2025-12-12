from conexion import ConexionDB

class DProducto:
    def __init__(self):
        self.__db = ConexionDB().conexionSupabase()
        self.__nombreTabla = 'tp_producto'

    def __ejecutarConsulta(self, consulta, tipoConsulta=None):
        try:
            if tipoConsulta == 'SELECT':
                resultado = consulta.execute().data
                print("Resultado de la consulta:", resultado)
            else:
                resultado = consulta.execute()
            return resultado
        except Exception as e:
            print(f"Error al ejecutar la consulta: {e}")
            return f'Error: {e}'

    def mostrarProductos(self):
        consulta = self.__db.table(self.__nombreTabla).select('*')
        return self.__ejecutarConsulta(consulta, 'SELECT')

    def insertarProducto(self, producto: dict):
        consulta = self.__db.table(self.__nombreTabla).insert({
            'pronombre': producto['proNombre'],
            'prodescripcion': producto['proDescripcion'],
            'categoriaid': producto['categoriaID'],
            'procantidad': producto['proCantidad'],
            'proprecio': producto['proPrecio']
        })
        return self.__ejecutarConsulta(consulta)

    def actualizarProducto(self, producto: dict, proid: int):
        consulta = self.__db.table(self.__nombreTabla).update({
            'pronombre': producto['proNombre'],
            'prodescripcion': producto['proDescripcion'],
            'categoriaid': producto['categoriaID'],
            'procantidad': producto['proCantidad'],
            'proprecio': producto['proPrecio']
        }).eq('proid', proid)
        return self.__ejecutarConsulta(consulta)

    def eliminarProducto(self, proid: int):
        consulta = self.__db.table(self.__nombreTabla).delete().eq('proid', proid)
        return self.__ejecutarConsulta(consulta)

    def obtenerCategorias(self):
        consulta = self.__db.table('ts_categoria').select('catid, catnombre')
        return self.__ejecutarConsulta(consulta, 'SELECT')
