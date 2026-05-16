from item_base import ItemBase

class ChapeuCangaceiro(ItemBase):

    def usar(self, jogador):
        print(f"{self.nome} equipado!")