from item import Item

class ItemBase(Item):

    def __init__(self, nome, raridade):
        self.nome = nome
        self.raridade = raridade

    def get_nome(self):
        return self.nome

    def get_raridade(self):
        return self.raridade