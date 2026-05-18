from menu import menu
from save import carregar_dados
from jogador import jogador, criar_personagem


carregar_dados()

if jogador["nome"] == "":
    criar_personagem()

menu()
