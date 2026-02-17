class GestorClientes:
    def __init__(self):
        self._clientes = []

    # Agregar cliente
    def agregar_cliente(self, cliente):
        self._clientes.append(cliente)

    # Eliminar cliente por ID
    def eliminar_cliente(self, id_cliente):
        self._clientes = [
            cliente for cliente in self._clientes
            if cliente._id_cliente != id_cliente
        ]

    # Buscar cliente por ID
    def buscar_cliente(self, id_cliente):
        for cliente in self._clientes:
            if cliente._id_cliente == id_cliente:
                return cliente
        return None

    # Listar todos los clientes
    def listar_clientes(self):
        for cliente in self._clientes:
            print(cliente.mostrar_info())