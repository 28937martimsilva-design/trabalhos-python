import random

numero_secreto = random.randint(1, 100)
tentativas = 0

print("JOGO ADIVINHA O NÚMERO")
print("Tenta descobrir o número entre 1 e 100.")

while True:
    numero = int(input("Introduz um número: "))
    tentativas += 1

    if numero < numero_secreto:
        print("O número secreto é maior!")

    elif numero > numero_secreto:
        print("O número secreto é menor!")

    else:
        print("Parabéns! Acertaste!")
        print("Fim de jogo!")
        print("Número de tentativas:", tentativas)
        break
    