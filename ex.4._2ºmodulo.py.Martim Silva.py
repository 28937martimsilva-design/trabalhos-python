def CalcularResultados(n1, n2):
    soma = n1 + n2
    produto = n1 * n2
    return soma, produto


# Programa principal
numero1 = int(input("Introduza o primeiro número: "))
numero2 = int(input("Introduza o segundo número: "))

soma, produto = CalcularResultados(numero1, numero2)

print("Soma:", soma)
print("Produto:", produto)


#Martim Silva