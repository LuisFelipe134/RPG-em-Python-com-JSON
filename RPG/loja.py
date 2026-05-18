from jogador import jogador
from save import salvar_dados

def loja():
    while True:
        print("\n===LOJA===")
        print(f"\nVocê tem {jogador['ouro']} moedas.")
        print("\n1- Comprar Poção de Cura (20 moedas).")
        print("2 - Comprar Poção de Mana (45 moedas).")
        print("3- Voltar")

        op = input("Escolha: ")
        
        if op == "1":
            if jogador['ouro'] >= 20:
                jogador['ouro'] -= 20
                jogador['inventario'].append("Poção de Cura")
                
                print("\nVocê comprou uma poção de cura!")
            else:
                print("Ouro insuficiente!")
                
        elif op == "2":
            if jogador['ouro'] >= 45:
                jogador['ouro'] -= 45
                jogador['inventario'].append("Poção de Mana")
                
                print("\nVocê comprou uma poção de mana!")
            else:
                print("Ouro insuficiente.")
                
        elif op == "3":
            print("Saindo da loja...")
            break
        else:
            
            print("Opção inválida")
            
    salvar_dados()
