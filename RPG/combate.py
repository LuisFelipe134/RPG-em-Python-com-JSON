from jogador import jogador, verificar_nivel
from save import salvar_dados
from inimigos import inimigos, bosses
from skills import skills

import random
import time


def combate(inimigo=None):

    if inimigo is None:
        inimigo = random.choice(inimigos).copy()

    print(f"\nUm {inimigo['nome']} de raridade {inimigo['raridade']} apareceu!")

    while inimigo['vida'] > 0 and jogador['vida'] > 0:

        print("\n1 - Atacar")
        print("2 - Usar skill")
        print("3 - Usar poção")
        print("4 - Fugir")

        opcao = input("Escolha: ")

        # ATAQUE NORMAL
        if opcao == "1":

            inimigo['vida'] -= jogador['ataque']

            if inimigo['vida'] < 0:
                inimigo['vida'] = 0

            print(f"\nVocê atacou o {inimigo['nome']}!")
            print(f"Vida do inimigo: {inimigo['vida']}")

            if inimigo['vida'] <= 0:

                print(f"\nVocê derrotou o {inimigo['nome']}!")

                xp = random.randint(inimigo['xp_min'], inimigo['xp_max'])
                ouro = random.randint(inimigo['ouro_min'], inimigo['ouro_max'])

                jogador['xp'] += xp
                jogador['ouro'] += ouro

                verificar_nivel()

                print(f"Você recebeu {xp} XP!")
                print(f"Você recebeu {ouro} moedas!")

                break

        # SKILLS
        elif opcao == "2":

            print("\n=== SKILLS ===")
            print(f"Mana: {jogador['mana']}/{jogador['mana_max']}")

            for i, skill in enumerate(skills, start=1):
                print(f"{i} - {skill['nome']} (Mana: {skill['mana']})")

            try:
                escolha = int(input("Escolha uma skill: "))
            except ValueError:
                print("Digite um número válido.")
                continue

            if escolha < 1 or escolha > len(skills):
                print("Skill inválida.")
                continue

            skill = skills[escolha - 1]

            if jogador['mana'] < skill['mana']:
                print("\nMana insuficiente!")
                continue

            jogador['mana'] -= skill['mana']

            # SKILL DE DANO
            if skill["tipo"] == "dano":

                inimigo['vida'] -= skill['dano']

                if inimigo['vida'] < 0:
                    inimigo['vida'] = 0

                print(f"\nVocê usou {skill['nome']}!")
                print(f"Dano causado: {skill['dano']}")
                print(f"Vida do inimigo: {inimigo['vida']}")

                if inimigo['vida'] <= 0:

                    print(f"\nVocê derrotou o {inimigo['nome']}!")

                    xp = random.randint(inimigo['xp_min'], inimigo['xp_max'])
                    ouro = random.randint(inimigo['ouro_min'], inimigo['ouro_max'])
                    

                    jogador['xp'] += xp
                    jogador['ouro'] += ouro
                    
                    jogador['mana'] += 15
                    if jogador['mana'] > jogador['maxa_max']:
                        jogador["mana"] = jogador['mana_max']

                    verificar_nivel()

                    print(f"Você recebeu {xp} XP!")
                    print(f"Você recebeu {ouro} moedas!")
                    print(f"Você recebeu 15 de mana")
                    

                    break

            # SKILL DE CURA
            elif skill["tipo"] == "cura":

                jogador['vida'] += skill['cura']

                if jogador['vida'] > jogador['vida_max']:
                    jogador['vida'] = jogador['vida_max']

                print(f"\nVocê usou {skill['nome']}!")
                print(f"Vida recuperada: {skill['cura']}")
                print(f"Vida atual: {jogador['vida']}")

        # POÇÃO
        elif opcao == "3":

            if "Poção de Cura" in jogador['inventario']:

                jogador['vida'] += 20

                if jogador['vida'] > jogador['vida_max']:
                    jogador['vida'] = jogador['vida_max']

                jogador['inventario'].remove("Poção de Cura")

                print("\nVocê usou uma poção de cura!")
                print(f"Vida atual: {jogador['vida']}")

            else:
                print("\nVocê não possui poções!")
                continue

        # FUGIR
        elif opcao == "4":

            chance = random.randint(1, 100)

            if chance <= 50:
                print("\nVocê conseguiu fugir!")
                break

            else:
                print("\nFalha ao fugir!")

        else:
            print("Opção inválida.")
            continue

        #ATAQUE INIMIGO
        jogador["vida"] -= inimigo["ataque"]

        if jogador["vida"] < 0:
            jogador["vida"] = 0

        print(f"\nO {inimigo['nome']} atacou você!")
        print(f"Sua vida: {jogador['vida']}")

        if jogador['vida'] <= 0:
            print("\nVocê morreu...")
            break

    salvar_dados()


def boss():

    inimigo = random.choice(bosses).copy()

    print("\nUM BOSS APARECEU")
    time.sleep(1)
    print(f"{inimigo['nome']} apareceu diante de você!!")

    combate(inimigo)
