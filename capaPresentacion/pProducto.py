import streamlit as st
from capaLogica.lProducto import LProducto

class PProducto:
    def __init__(self):
        self.lProducto = LProducto()
        self.construirInterfaz()

    def construirInterfaz(self):
        st.title("Gestión de Productos")
        
        menu = st.radio("Selecciona una opción", ["Agregar Nuevo Producto", "Editar Producto", "Eliminar Producto"])
        
        if menu == "Agregar Nuevo Producto":
            self.mostrarFormularioNuevo()
        elif menu == "Editar Producto":
            self.mostrarFormularioEdicion()
        elif menu == "Eliminar Producto":
            self.mostrarFormularioEliminar()

        st.markdown("---")
        self.mostrarProductos()

    def mostrarFormularioNuevo(self):
        st.subheader("Agregar Nuevo Producto")
        
        # Campo: Nombre del Producto
        txtNombre = st.text_input('Nombre del Producto', max_chars=30)
        nombre_valido = len(txtNombre) > 0  # El nombre debe tener al menos un carácter

        # Campo: Descripción del Producto
        txtDescripcion = st.text_area('Descripción del Producto', max_chars=100)

        # Campo: Selección de Categoría
        categorias = self.lProducto.obtenerCategorias()
        categoria_nombre = st.selectbox('Selecciona la categoría', 
                                       [categoria['catnombre'] for categoria in categorias], 
                                       format_func=lambda x: x)
        try:
            categoriaID = next(categoria['catid'] for categoria in categorias if categoria['catnombre'] == categoria_nombre)
        except StopIteration:
            categoriaID = None

        # Campo: Cantidad del Producto (inicializado en 0)
        cantidad = st.number_input('Cantidad', min_value=0, step=1, value=0)  # Se establece el valor inicial en 0
        cantidad_valida = cantidad > 0  # La cantidad debe ser mayor que 0

        # Campo: Precio del Producto (inicializado en 0.01)
        precio = st.number_input('Precio', min_value=0.00, format="%.2f", value=0.00)  # Se establece el valor inicial en 0.01
        precio_valido = precio > 0  # El precio debe ser mayor que 0

        # Validación general para habilitar el botón de guardar
        habilitar_guardar = nombre_valido and cantidad_valida and precio_valido

        if not habilitar_guardar:
            st.warning("Por favor, complete los campos requeridos (Nombre, Cantidad, Precio).")

        # Botón de Guardar
        if habilitar_guardar:
            btnGuardar = st.button('Guardar')  # El botón está habilitado solo cuando todos los campos son válidos
        else:
            btnGuardar = None  # Si no se cumplen las condiciones, el botón no aparece

        # Procesar los datos si el formulario se envía
        if btnGuardar:
            if categoriaID is not None:
                producto = {
                    'proNombre': txtNombre,
                    'proDescripcion': txtDescripcion,
                    'categoriaID': categoriaID,
                    'proCantidad': cantidad,
                    'proPrecio': precio
                }
                self.insertarProducto(producto)
            else:
                st.error("Error: La categoría seleccionada no es válida.")

    def mostrarFormularioEdicion(self):
        st.subheader("Editar Producto")
        
        selected_product = st.selectbox('Selecciona el producto a editar', self.obtenerProductosParaEditar())
        
        if selected_product:
            producto = self.obtenerProductoPorID(selected_product)
            
            # Obtener las categorías de la base de datos
            categorias = self.lProducto.obtenerCategorias()

            # Campo de edición
            txtNombre = st.text_input('Nombre del Producto', value=producto['pronombre'], max_chars=30)
            nombre_valido = len(txtNombre) > 0  # El nombre debe tener al menos un carácter

            # Descripción
            txtDescripcion = st.text_area('Descripción del Producto', value=producto['prodescripcion'], max_chars=100)

            # Categoría
            categoria_nombre = st.selectbox('Selecciona la categoría', 
                                           [categoria['catnombre'] for categoria in categorias], 
                                           index=[categoria['catid'] for categoria in categorias].index(producto['categoriaid']), 
                                           format_func=lambda x: x)

            try:
                categoriaID = next(categoria['catid'] for categoria in categorias if categoria['catnombre'] == categoria_nombre)
            except StopIteration:
                categoriaID = None

            # Cantidad
            cantidad = st.number_input('Cantidad', min_value=0, value=producto['procantidad'])
            cantidad_valida = cantidad > 0

            # Precio (inicializado en el valor del producto, pero con validación)
            precio = st.number_input('Precio', min_value=0.00, value=max(producto['proprecio'], 0.01), format="%.2f")  # El valor mínimo es 0.01
            precio_valido = precio >= 0.01  # El precio debe ser mayor o igual a 0.01

            habilitar_guardar = nombre_valido and cantidad_valida and precio_valido

            if not habilitar_guardar:
                st.warning("Por favor, complete los campos requeridos (Nombre, Cantidad, Precio).")

            if habilitar_guardar:
                btnGuardar = st.button('Guardar cambios')  # Solo aparece si se cumplen las condiciones
            else:
                btnGuardar = None

            if btnGuardar:
                if categoriaID is not None:
                    updated_producto = {
                        'proNombre': txtNombre,
                        'proDescripcion': txtDescripcion,
                        'categoriaID': categoriaID,
                        'proCantidad': cantidad,
                        'proPrecio': precio
                    }
                    self.actualizarProducto(updated_producto, producto['proid'])
                    st.toast(f'Producto {producto["proid"]} actualizado correctamente', icon='👍', duration='short')
                else:
                    st.error("Error: La categoría seleccionada no es válida.")

    def mostrarFormularioEliminar(self):
        st.subheader("Eliminar Producto")
        
        selected_product = st.selectbox('Selecciona el producto a eliminar', self.obtenerProductosParaEliminar())
        
        if selected_product:
            producto = self.obtenerProductoPorID(selected_product)
            with st.form(key="delete_form"):
                txtConfirmar = st.text_input(f"Escribe 'Eliminar' para confirmar eliminación de {producto['pronombre']}")

                btnEliminar = st.form_submit_button('Eliminar Producto')
                
                if btnEliminar:
                    if txtConfirmar == "Eliminar":
                        self.eliminarProducto(producto['proid'])
                        st.toast(f'Producto {producto["proid"]} eliminado correctamente', icon='👍', duration='short')

    def mostrarProductos(self):
        listaProductos = self.lProducto.mostrarProductos()
        st.subheader("Productos Registrados")
        
        if listaProductos:
            data = [{
                "ID": producto["proid"],
                "Nombre": producto["pronombre"],
                "Descripción": producto["prodescripcion"],
                "Categoría": producto["categoriaid"],
                "Cantidad": producto["procantidad"],
                "Precio": producto["proprecio"],
                "Estado": producto["estadoproductoid"],
                "Fecha de Registro": producto["proregistrofecha"]
            } for producto in listaProductos]

            st.dataframe(data, use_container_width=True)
        else:
            st.write("No hay productos registrados")

    def obtenerProductosParaEditar(self):
        productos = self.lProducto.mostrarProductos()
        return [producto['proid'] for producto in productos]

    def obtenerProductosParaEliminar(self):
        productos = self.lProducto.mostrarProductos()
        return [producto['proid'] for producto in productos]

    def obtenerProductoPorID(self, proid):
        productos = self.lProducto.mostrarProductos()
        return next(producto for producto in productos if producto['proid'] == proid)

    def editarProducto(self, producto):
        st.session_state["selected_product"] = producto

    def eliminarProducto(self, proid):
        self.lProducto.eliminarProducto(proid)
        st.toast(f'Producto {proid} eliminado correctamente', icon='👍', duration='short')

    def insertarProducto(self, producto: dict):
        self.lProducto.insertarProducto(producto)
        st.toast('Producto guardado correctamente', icon='👍', duration='short')

    def actualizarProducto(self, producto: dict, proid: int):
        self.lProducto.actualizarProducto(producto, proid)
        st.toast(f'Producto {proid} actualizado correctamente', icon='👍', duration='short')
