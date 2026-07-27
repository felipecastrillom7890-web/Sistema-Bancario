import json
import os

RUTA = "data/cuentas.json"


def cargar_cuentas():
    if not os.path.exists(RUTA):
        return []

    with open(RUTA, "r", encoding="utf-8") as archivo:
        try:
            return json.load(archivo)
        except:
            return []


def guardar_cuentas(cuentas):
    with open(RUTA, "w", encoding="utf-8") as archivo:
        json.dump(cuentas, archivo, indent=4)


def crear_cuenta(numero, cliente):
    cuentas = cargar_cuentas()

    for cuenta in cuentas:
        if cuenta["numero"] == numero:
            print("La cuenta ya existe.")
            return

    nueva_cuenta = {
        "numero": numero,
        "cliente": cliente,
        "saldo": 0
    }

    cuentas.append(nueva_cuenta)
    guardar_cuentas(cuentas)
    print("Cuenta creada correctamente.")


def consultar_saldo(numero):
    cuentas = cargar_cuentas()

    for cuenta in cuentas:
        if cuenta["numero"] == numero:
            print(f"Cliente: {cuenta['cliente']}")
            print(f"Saldo: {cuenta['saldo']}")
            return

    print("Cuenta no encontrada.")


def consignar(numero, valor):
    cuentas = cargar_cuentas()

    for cuenta in cuentas:
        if cuenta["numero"] == numero:
            cuenta["saldo"] += valor
            guardar_cuentas(cuentas)
            print("Consignación realizada correctamente.")
            return

    print("Cuenta no encontrada.")


def retirar(numero, valor):
    cuentas = cargar_cuentas()

    for cuenta in cuentas:
        if cuenta["numero"] == numero:
            if cuenta["saldo"] >= valor:
                cuenta["saldo"] -= valor
                guardar_cuentas(cuentas)
                print("Retiro realizado correctamente.")
            else:
                print("Saldo insuficiente.")
            return

    print("Cuenta no encontrada.")


def listar_cuentas():
    cuentas = cargar_cuentas()

    if len(cuentas) == 0:
        print("No hay cuentas registradas.")
        return

    print("\n===== LISTA DE CUENTAS =====")
    for cuenta in cuentas:
        print(f"Número: {cuenta['numero']}")
        print(f"Cliente: {cuenta['cliente']}")
        print(f"Saldo: {cuenta['saldo']}")
        print("-" * 30)git status