class Cuenta:
    def __init__(self, numero, cliente, saldo=0):
        self.numero = numero
        self.cliente = cliente
        self.saldo = saldo

    def to_dict(self):
        return {
            "numero": self.numero,
            "cliente": self.cliente,
            "saldo": self.saldo
        }