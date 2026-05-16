from inventario import Inventario

class Jogador:

    def __init__(self, nome):
        self.nome = nome
        self.vida = 100
        self.inventario = Inventario()

    def mostrar_status(self):

        print(f"Jogador: {self.nome}")
        print(f"Vida: {self.vida}")

    def recuperar_vida(self, valor):

        self.vida += valor

        if self.vida > 100:
            self.vida = 100

        print(f"Vida atual: {self.vida}")