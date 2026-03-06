import random

print("Bem-vindo ao jogo de Adivinhação!")
# Corrigido: importação e vírgula no random.randint
numero_secreto = random.randint(1, 100)
tentativas = 0
max_tentativas = 5
acertou = False

# O loop precisa atualizar o palpite dentro dele
while tentativas < max_tentativas:
    palpite = int(input(f"Tentativa {tentativas + 1}/{max_tentativas} - Digite um número entre 1 e 100: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        acertou = True
        break
    elif palpite < numero_secreto:
        print("O número secreto é maior.")
    else:
        print("O número secreto é menor.")

if not acertou:
    # Corrigido: f-string para exibir o número
    print(f"Você esgotou suas tentativas. O número secreto era {numero_secreto}.")
