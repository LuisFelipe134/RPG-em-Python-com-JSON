import json
from jogador import jogador

def salvar_dados():
    with open("rpg.json", "w") as arquivo:
        json.dump(jogador, arquivo, indent=4, ensure_ascii=False)

def carregar_dados():

    global jogador

    try:
        with open("rpg.json", "r") as arquivo:

            dados = json.load(arquivo)

            jogador.update(dados)

            if "vida_max" not in jogador:
                jogador["vida_max"] = 100

            if "arma" not in jogador:
                jogador["arma"] = None

            if "mana" not in jogador:
                jogador["mana"] = 50

            if "mana_max" not in jogador:
                jogador["mana_max"] = 50

    except FileNotFoundError:
        print("Nenhum save encontrado.")
