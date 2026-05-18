from jogador import mostrar_status, ver_inventario
from exploracao import explorar
from loja import loja
from save import salvar_dados
from descanso import descansar

def menu():
    while True:
        print("\n=== RPG ===")
        print("1 - Ver status")
        print("2 - Explorar")
        print("3 - Inventário")
        print("4 - Loja")
        print("5 - Descansar")
        print("6 - Salvar jogo")
        print("7 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            mostrar_status()

        elif opcao == "2":
            explorar()

        elif opcao == "3":
            ver_inventario()
        
        elif opcao == "4":
            loja()
        
        elif opcao == "5":
            descansar()
            
        elif opcao == "6":
            salvar_dados()
            print("Jogo salvo.")

        elif opcao == "7":
            print("Saindo do jogo...")
            break

        else:
            print("Opção inválida.")
