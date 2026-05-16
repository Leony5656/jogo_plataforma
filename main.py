from jogador import Jogador
from pocao_cura import PocaoCura
from chapeu_cangaceiro import ChapeuCangaceiro
from espada import Espada

jogador = Jogador("Leony")

pocao = PocaoCura(
    "Poção de Cura",
    50,
    "Comum"
)

chapeu = ChapeuCangaceiro(
    "Chapéu de Cangaceiro",
    "Raro"
)

espada = Espada(
    "Espada Antiga",
    "Lendário"
)

jogador.inventario.adicionar_item(pocao)
jogador.inventario.adicionar_item(chapeu)
jogador.inventario.adicionar_item(espada)

jogador.inventario.listar_itens()

print("\nUsando itens:\n")

pocao.usar(jogador)
chapeu.usar(jogador)
espada.usar(jogador)

print("\nVerificando objetivo do jogo...\n")

if (
    jogador.inventario.possui_item("Chapéu de Cangaceiro")
    and
    jogador.inventario.possui_item("Espada Antiga")
):
    print("Você coletou os itens necessários!")
    print("PARABÉNS! Você zerou o jogo!")
else:
    print("Ainda faltam itens para concluir o jogo.")