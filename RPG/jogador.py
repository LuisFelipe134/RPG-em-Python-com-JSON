jogador = {
    "nome": "",
    "vida": 100,
    "vida_max": 100,
    
    "ataque": 10,
    "arma": None,
    "mana": 50,
    "mana_max": 50,
    "xp": 0,
    "nivel": 1,
    
    "ouro": 0,
    "inventario": []
}



def criar_personagem():
    
    from save import salvar_dados

    if jogador["nome"] != "":
        print("Já existe um personagem criado.")
        return

    nome = input("Dê um nome para o seu personagem: ")

    jogador["nome"] = nome
    salvar_dados()

    print(f"\nPersonagem {nome} criado com sucesso!")

    
def mostrar_status():
    print("\n=== STATUS ===")
    print(f"Nome: {jogador['nome']}")
    print(f"Vida: {jogador['vida']}/{jogador['vida_max']}")
    print(f"Mana: {jogador['mana']}/{jogador['mana_max']}")
    print(f"Ataque: {jogador['ataque']}")
    print(f"XP: {jogador['xp']}")
    print(f"Nível: {jogador['nivel']}")
    print(f"Ouro: {jogador['ouro']}")
    if jogador["arma"] is not None:
        print(f"Arma: {jogador['arma']['nome']}")
    else:
        print("Arma: Nenhuma")
    
def ver_inventario():

    from save import salvar_dados

    while True:

        print("\n=== INVENTÁRIO ===")

        if len(jogador["inventario"]) == 0:
            print("Inventário vazio.")
            return

        for i, item in enumerate(jogador["inventario"], start=1):
            print(f"{i} - {item}")

        print("\n0 - Voltar")

        try:
            opcao = int(input("Escolha um item: "))
        except ValueError:
            print("Digite um número válido.")
            continue

        if opcao == 0:
            break

        if opcao < 1 or opcao > len(jogador["inventario"]):
            print("Opção inválida.")
            continue

        item_escolhido = jogador["inventario"][opcao - 1]

        # POÇÃO DE CURA
        if item_escolhido == "Poção de Cura":

            jogador["vida"] += 20

            if jogador["vida"] > jogador["vida_max"]:
                jogador["vida"] = jogador["vida_max"]

            jogador["inventario"].remove("Poção de Cura")

            print("\nVocê usou uma Poção de Cura!")
            print(f"Vida atual: {jogador['vida']}")

        # POÇÃO DE MANA
        elif item_escolhido == "Poção de Mana":

            jogador["mana"] += 20

            if jogador["mana"] > jogador["mana_max"]:
                jogador["mana"] = jogador["mana_max"]

            jogador["inventario"].remove("Poção de Mana")

            print("\nVocê usou uma Poção de Mana!")
            print(f"Mana atual: {jogador['mana']}")

        salvar_dados()

       
        
def equipar_arma(nova_arma):
    if jogador["arma"] is not None:
        
        jogador["ataque"] -= jogador["arma"]["ataque"]
        
    jogador["arma"] = nova_arma
    jogador["ataque"] += nova_arma["ataque"]
    
    print(f"\nVocê equipou {nova_arma['nome']}!")
    
    
def verificar_nivel():

    xp_necessario = jogador['nivel'] * 50

    while jogador['xp'] >= xp_necessario:

        jogador['xp'] -= xp_necessario
        jogador['nivel'] += 1

        jogador['ataque'] += 5

        jogador['vida_max'] += 20
        jogador['vida'] = jogador['vida_max']

        jogador['mana_max'] += 10
        jogador['mana'] = jogador['mana_max']

        print(f"\nVocê subiu para o nível {jogador['nivel']}!")

        xp_necessario = jogador['nivel'] * 50
