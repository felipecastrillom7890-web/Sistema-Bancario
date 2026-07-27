import json
import os

from models.cliente import Cliente


RUTA = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "clientes.json"
)


class ClienteController:

    def cargar_clientes(self):
        if not os.path.exists(RUTA):
            return []

        with open(RUTA, "r", encoding="utf-8") as archivo:
            return json.load(archivo)


    def guardar_clientes(self, clientes):
        with open(RUTA, "w", encoding="utf-8") as archivo:
            json.dump(
                clientes,
                archivo,
                indent=4,
                ensure_ascii=False
            )


    def registrar_cliente(self):

        print("\n========== REGISTRO DE CLIENTE ==========")

        clientes = self.cargar_clientes()

        documento = input("Documento: ")

        for cliente in clientes:
            if cliente["documento"] == documento:
                print("\n❌ Ya existe un cliente con ese documento.")
                return


        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        fecha_nacimiento = input("Fecha de nacimiento (AAAA-MM-DD): ")
        genero = input("Género: ")
        correo = input("Correo electrónico: ")


        for cliente in clientes:
            if cliente["correo"] == correo:
                print("\n❌ Ese correo ya está registrado.")
                return


        telefono = input("Teléfono: ")
        direccion = input("Dirección: ")
        ciudad = input("Ciudad: ")


        nuevo_cliente = Cliente(
            documento,
            nombre,
            apellido,
            fecha_nacimiento,
            genero,
            correo,
            telefono,
            direccion,
            ciudad
        )


        clientes.append(nuevo_cliente.to_dict())

        self.guardar_clientes(clientes)

        print("\n✅ Cliente registrado correctamente.")



    def listar_clientes(self):

        clientes = self.cargar_clientes()


        if not clientes:
            print("\nNo hay clientes registrados.")
            return


        print("\n============= CLIENTES =============")


        for cliente in clientes:

            print("--------------------------------------")
            print(f"Documento : {cliente['documento']}")
            print(f"Nombre    : {cliente['nombre']}")
            print(f"Apellido  : {cliente['apellido']}")
            print(f"Nacimiento: {cliente['fecha_nacimiento']}")
            print(f"Género    : {cliente['genero']}")
            print(f"Correo    : {cliente['correo']}")
            print(f"Teléfono  : {cliente['telefono']}")
            print(f"Dirección : {cliente['direccion']}")
            print(f"Ciudad    : {cliente['ciudad']}")



    def buscar_cliente(self):

        clientes = self.cargar_clientes()


        documento = input("\nIngrese el documento del cliente: ")


        for cliente in clientes:

            if cliente["documento"] == documento:

                print("\n========== CLIENTE ENCONTRADO ==========")

                print(f"Documento : {cliente['documento']}")
                print(f"Nombre    : {cliente['nombre']}")
                print(f"Apellido  : {cliente['apellido']}")
                print(f"Nacimiento: {cliente['fecha_nacimiento']}")
                print(f"Género    : {cliente['genero']}")
                print(f"Correo    : {cliente['correo']}")
                print(f"Teléfono  : {cliente['telefono']}")
                print(f"Dirección : {cliente['direccion']}")
                print(f"Ciudad    : {cliente['ciudad']}")

                return


        print("\n❌ Cliente no encontrado.")




    def editar_cliente(self):

        clientes = self.cargar_clientes()

        documento = input("\nDocumento del cliente a editar: ")


        for cliente in clientes:

            if cliente["documento"] == documento:


                print("\n========== EDITAR CLIENTE ==========")


                cliente["nombre"] = input(
                    f"Nombre ({cliente['nombre']}): "
                ) or cliente["nombre"]


                cliente["apellido"] = input(
                    f"Apellido ({cliente['apellido']}): "
                ) or cliente["apellido"]


                cliente["fecha_nacimiento"] = input(
                    f"Fecha ({cliente['fecha_nacimiento']}): "
                ) or cliente["fecha_nacimiento"]


                cliente["genero"] = input(
                    f"Género ({cliente['genero']}): "
                ) or cliente["genero"]


                cliente["correo"] = input(
                    f"Correo ({cliente['correo']}): "
                ) or cliente["correo"]


                cliente["telefono"] = input(
                    f"Teléfono ({cliente['telefono']}): "
                ) or cliente["telefono"]


                cliente["direccion"] = input(
                    f"Dirección ({cliente['direccion']}): "
                ) or cliente["direccion"]


                cliente["ciudad"] = input(
                    f"Ciudad ({cliente['ciudad']}): "
                ) or cliente["ciudad"]


                self.guardar_clientes(clientes)


                print("\n✅ Cliente actualizado correctamente.")

                return



        print("\n❌ Cliente no encontrado.")




    def eliminar_cliente(self):

        clientes = self.cargar_clientes()


        documento = input("\nDocumento del cliente a eliminar: ")


        for cliente in clientes:


            if cliente["documento"] == documento:


                confirmacion = input(
                    f"\n¿Eliminar a {cliente['nombre']}? (S/N): "
                ).upper()



                if confirmacion == "S":

                    clientes.remove(cliente)

                    self.guardar_clientes(clientes)

                    print("\n✅ Cliente eliminado correctamente.")


                else:

                    print("\nOperación cancelada.")


                return



        print("\n❌ Cliente no encontrado.")