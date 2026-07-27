```python
from controllers.cliente_controller import ClienteController

from controllers.cuenta_controller import (
    crear_cuenta,
    consultar_saldo,
    consignar,
    retirar,
    listar_cuentas
)


controller = ClienteController()


def leer_valor(mensaje):
    while True:
        try:
            valor = input(mensaje)

            # Permite formatos como 1.000 o 10.000
            valor = valor.replace(".", "")

            return float(valor)

        except ValueError:
            print("❌ Valor inválido. Digite solamente números.")



while True:

    print("\n========================================")
    print("          SISTEMA BANCARIO")
    print("========================================")
    print("1. Registrar cliente")
    print("2. Listar clientes")
    print("3. Buscar cliente")
    print("4. Editar cliente")
    print("5. Eliminar cliente")
    print("6. Crear cuenta")
    print("7. Consultar saldo")
    print("8. Consignar dinero")
    print("9. Retirar dinero")
    print("10. Listar cuentas")
    print("11. Salir")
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

        numero = input("Número de cuenta: ")
        cliente = input("Documento del cliente: ")

        crear_cuenta(numero, cliente)



    elif opcion == "7":

        numero = input("Número de cuenta: ")

        consultar_saldo(numero)



    elif opcion == "8":

        numero = input("Número de cuenta: ")

        valor = leer_valor(
            "Valor a consignar: "
        )

        consignar(numero, valor)



    elif opcion == "9":

        numero = input("Número de cuenta: ")

        valor = leer_valor(
            "Valor a retirar: "
        )

        retirar(numero, valor)



    elif opcion == "10":

        listar_cuentas()



    elif opcion == "11":

        print("\n¡Gracias por usar el Sistema Bancario!")
        break



    else:

        print("\n❌ Opción no válida. Intente nuevamente.")
```
