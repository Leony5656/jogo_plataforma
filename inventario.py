class Inventario:

    def __init__(self):
        self.itens = []

    def adicionar_item(self, item):

        self.itens.append(item)

        print(f"{item.get_nome()} foi adicionado ao inventário.")

    def listar_itens(self):

        print("\nItens coletados:")

        for item in self.itens:
            print(f"- {item.get_nome()} [{item.get_raridade()}]")

    def possui_item(self, nome_item):

        for item in self.itens:

            if item.get_nome() == nome_item:
                return True

        return False