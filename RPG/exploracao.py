from combate import combate, boss
from armas import armas
from jogador import jogador, equipar_arma
from save import salvar_dados
import random
import time


def explorar():
    print("\nVocê saiu para explorar..")
    time.sleep(1)
    
    evento = random.randint(1, 100)
    
    if evento <= 50:
        combate()
        
    elif evento <= 70:
        ouro = random.randint(10, 50)
        
        jogador['ouro'] += ouro
        
        print(f"Parabéns, você encontrou {ouro} moedas!")
        
    elif evento <= 90:
        item = random.choice(["Poção de Cura", "Poção de Mana"])
        
        jogador['inventario'].append(item)
        
        print(f"Você encontrou uma {item}!")
    
    elif evento <= 98:
        arma = random.choice(armas)
        
        print(f"\nVocê encontrou {arma['nome']}!")
        print(f"Raridade: {arma['raridade']}.")
        print(f"Dano: {arma['ataque']}")
        
        equipar = input("Deseja equipar? (s/n): ").lower()
        if equipar == "s":
            equipar_arma(arma)
        elif equipar == "n":
            print(f"{arma['nome']} não equipada!")
        else:
            print("Opção inválida.")
    else:
        boss()
        
    salvar_dados()
    print("Progresso salvo.")
