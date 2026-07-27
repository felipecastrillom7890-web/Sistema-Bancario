from controllers.cliente_controller import ClienteController

controller = ClienteController()

while True:
    print("\n========================================")
    print("       SISTEMA BANCARIO")
    print("========================================")
    print("1. Registrar cliente")
    print("2. Listar clientes")
    print("3. Buscar cliente")
    print("4. Editar cliente")
    print("5. Eliminar cliente")
    print("6. Salir")
    print("========================================")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        controller.registrar_cliente()

    elif opcion == "2":
        controller.listar_clientes()

    elif opcion == "3":
        controller.buscar_cliente()

    elif opcion == "4":
        controller.editar_cliente()

    elif opcion == "5":
        controller.eliminar_cliente()

    elif opcion == "6":
        print("\n¡Gracias por usar el Sistema Bancario!")
        break

    else:
        print("\n❌ Opción no válida. Intente nuevamente.")