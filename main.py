from cliente import ClienteRegular, ClientePremium, ClienteCorporativo
from gestor_clientes import GestorClientes

def crear_gestor_con_clientes():
    gestor = GestorClientes()
    gestor.agregar_cliente(ClienteRegular(1, "Juan Pérez", "juan@email.com", "123456789", "Santiago"))
    gestor.agregar_cliente(ClientePremium(2, "Ana López", "ana@email.com", "987654321", "Valparaíso", 15))
    gestor.agregar_cliente(ClienteCorporativo(3, "Carlos Ruiz", "carlos@email.com", "456123789", "Concepción", "TechCorp"))
    return gestor

def mostrar_menu():
    print("\n=== MENÚ DE CLIENTES ===")
    print("1. Listar clientes")
    print("2. Buscar cliente por ID")
    print("3. Eliminar cliente por ID")
    print("4. Salir")

def main():
    gestor = crear_gestor_con_clientes()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- LISTA DE CLIENTES ---")
            gestor.listar_clientes()

        elif opcion == "2":
            try:
                id_buscar = int(input("Ingrese el ID del cliente a buscar: "))
                cliente = gestor.buscar_cliente(id_buscar)
                if cliente:
                    print(cliente.mostrar_info())
                else:
                    print("Cliente no encontrado.")
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "3":
            try:
                id_eliminar = int(input("Ingrese el ID del cliente a eliminar: "))
                gestor.eliminar_cliente(id_eliminar)
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()


