from item_base import ItemBase

class PocaoCura(ItemBase):

    def __init__(self, nome, cura, raridade):
        super().__init__(nome, raridade)
        self.cura = cura

    def usar(self, jogador):

        print(f"{self.nome} usada!")
        jogador.recuperar_vida(self.cura)