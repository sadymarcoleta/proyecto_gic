class Cliente:
    def __init__(self, id_cliente, nombre, email, telefono, direccion):
        self._id_cliente = id_cliente
        self._nombre = nombre
        self._email = email
        self._telefono = telefono
        self._direccion = direccion

    # Método para mostrar información
    def mostrar_info(self):
        return f"ID: {self._id_cliente}, Nombre: {self._nombre}"

    # Método para actualizar datos
    def actualizar_datos(self, nombre=None, email=None, telefono=None, direccion=None):
        if nombre:
            self._nombre = nombre
        if email:
            self._email = email
        if telefono:
            self._telefono = telefono
        if direccion:
            self._direccion = direccion

    # Método especial __str__
    def __str__(self):
        return f"Cliente({self._id_cliente}, {self._nombre})"

    # Método especial __eq__
    def __eq__(self, otro):
        return self._id_cliente == otro._id_cliente
    
class ClienteRegular(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, direccion):
        super().__init__(id_cliente, nombre, email, telefono, direccion)

    def mostrar_info(self):
        return f"[Regular] {super().mostrar_info()}"
    
class ClientePremium(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, direccion, descuento):
        super().__init__(id_cliente, nombre, email, telefono, direccion)
        self._descuento = descuento

    def mostrar_info(self):
        return f"[Premium] {super().mostrar_info()} - Descuento: {self._descuento}%"
    

class ClienteCorporativo(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, direccion, empresa):
        super().__init__(id_cliente, nombre, email, telefono, direccion)
        self._empresa = empresa

    def mostrar_info(self):
        return f"[Corporativo] {super().mostrar_info()} - Empresa: {self._empresa}"
    

