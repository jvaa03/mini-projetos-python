tabuleiro = [["1","2","3"], 
             ["4","5","6"],
             ["7","8","9"]]

def mostra_tabuleiro(tab):
    for linha in tab:
        print (" | ".join(linha))

def verificar_vitoria(tab,jogador):
#Linhas
    for i in range(3):
        if tab[i][0] == jogador and tab[i][1] == jogador and tab[i][2] == jogador:
            return True
          
#Colunas
    for i in range(3):
        if tab[0][i] == jogador and tab[1][i] == jogador and tab[2][i] == jogador:
            return True
          
#Primeira Diagonal
    if tab[0][0] == jogador and tab[1][1] == jogador and tab[2][2] == jogador:
        return True
#Segunda Diagonal 
    if tab[0][2] == jogador and tab[1][1] == jogador and tab[2][0] == jogador:
        return True
    
    return False           

jogador_atual = "X"

for rodada in range(9):
    mostra_tabuleiro(tabuleiro)
    while True:
        escolha = input(f"Jogador {jogador_atual}, escolha uma posição de 1 a 9: ")
        
        if not escolha.isdigit():
            print("Digite apenas números!")
            continue
        
        posicao = int(escolha)
        
        if posicao < 1 or posicao > 9:
            print("Posição inválida!, escolha uma posição de 1 a 9: ")
            continue
        
        posicao -= 1
        linha, coluna = posicao // 3, posicao % 3
    
    
        if tabuleiro[linha][coluna] in ["X", "O"]:
            print("posição já preenchida, tente outra!")
            continue
        break

    tabuleiro[linha][coluna] = jogador_atual
    
    if verificar_vitoria(tabuleiro,jogador_atual):
        mostra_tabuleiro(tabuleiro)
        print(f"\nJogador {jogador_atual} venceu!!")
        break


    if jogador_atual == "O":
        jogador_atual = "X"
    else:
        jogador_atual = "O"
    
else:
    mostra_tabuleiro(tabuleiro)
    print("\nEmpate!,ninguem venceu!")