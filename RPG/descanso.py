from jogador import jogador
from save import salvar_dados
from combate import combate

import random
import time


def descansar():

    print("\nVocê monta uma fogueira...")
    time.sleep(2)

    chance = random.randint(1, 100)

    # EMBOSCADA
    if chance <= 25:

        print("\nUm inimigo apareceu durante o descanso!")
        time.sleep(1)

        combate()

        return

    # DESCANSO NORMAL
    print("Você consegue descansar em paz...")
    time.sleep(2)

    jogador["vida"] = jogador["vida_max"]
    jogador["mana"] = jogador["mana_max"]

    print("\nVida e mana recuperadas!")

    salvar_dados()
