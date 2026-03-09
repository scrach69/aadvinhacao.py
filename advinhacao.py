import random

print("### BEM-VINDO AO JOGO DE ADIVINHAÇÃO ###")

# 1) MENU DE DIFICULDADE
print("Escolha o nível de dificuldade:")
print("(1) Fácil: 10 tentativas | 0 a 10")
print("(2) Médio: 7 tentativas  | 0 a 50")
print("(3) Difícil: 5 tentativas | 0 a 100")

opcao = input("Digite o número da opção: ")

if opcao == "1":
    tentativas_max = 10
    sorteio_max = 10
elif opcao == "2":
    tentativas_max = 7
    sorteio_max = 50
else:
    # Padrão caso o usuário digite algo inválido ou escolha o 3
    tentativas_max = 5
    sorteio_max = 100
    print("Nível Difícil selecionado!")

# Sorteio acontece UMA VEZ após definir a dificuldade
numero_sorteado = random.randint(0, sorteio_max)
tentativa_atual = 1
errou = True

# LOOP DE TENTATIVAS
while tentativa_atual <= tentativas_max:
    print(f"\nTentativa {tentativa_atual} de {tentativas_max}")
    chute = int(input(f"Chute um número entre 0 e {sorteio_max}: "))

    if chute == numero_sorteado:
        print("Parabéns, você é o bonzão mesmo!")
        errou = False
        break
    
    # 2) ADIÇÃO DE DICAS (MAIOR OU MENOR)
    elif chute < numero_sorteado:
        print("Dica: O número sorteado é MAIOR que o seu chute.")
    else:
        print("Dica: O número sorteado é MENOR que o seu chute.")

    tentativa_atual += 1

# FINALIZAÇÃO
if errou:
    print(f"\nQue pena! Suas tentativas acabaram. O número era: {numero_sorteado}")

print("### FIM DO JOGO ###")