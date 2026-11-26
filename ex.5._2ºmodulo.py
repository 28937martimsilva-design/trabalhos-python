import os
os.system("cls")


# Programa para registar e analisar as classificações de 10 alunos

# Função para calcular a média da turma
def calcular_media(notas):
    return sum(notas) / len(notas)


# Função para contar as classificações positivas (>= 10)
def contar_positivas(notas):
    contador = 0
    for nota in notas:
        if nota >= 10:
            contador += 1
    return contador


# Função para contar os alunos com Bom (14 a 17)
def contar_bons(notas):
    contador = 0
    for nota in notas:
        if 14 <= nota <= 17:
            contador += 1
    return contador


# Função para contar os alunos com Excelente (18 a 20)
def contar_excelentes(notas):
    contador = 0
    for nota in notas:
        if 18 <= nota <= 20:
            contador += 1
    return contador


# Procedimento para apresentar o relatório
def mostrar_relatorio(notas):
    media = calcular_media(notas)
    positivas = contar_positivas(notas)
    negativas = len(notas) - positivas
    bons = contar_bons(notas)
    excelentes = contar_excelentes(notas)

    print("\n========== RELATÓRIO DA TURMA ==========")

    print("Lista das classificações:", notas)
    print(f"Média da turma: {media:.2f}")
    print("Maior classificação:", max(notas))
    print("Menor classificação:", min(notas))
    print("Número de classificações positivas:", positivas)
    print("Número de classificações negativas:", negativas)
    print("Número de alunos com Bom:", bons)
    print("Número de alunos com Excelente:", excelentes)

    print("========================================")


# Programa principal

notas = []

# Ler as classificações dos 10 alunos
for i in range(10):
    nota = float(input(f"Introduza a classificação do aluno {i + 1}: "))

    while nota < 0 or nota > 20:
        print("Classificação inválida! Introduza uma nota entre 0 e 20.")
        nota = float(input(f"Introduza novamente a classificação do aluno {i + 1}: "))

    notas.append(nota)


# Apresentar o relatório final
mostrar_relatorio(notas)

