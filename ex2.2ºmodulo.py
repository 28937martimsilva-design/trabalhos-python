def CalcularPrecoFinal(preco, desconto):
    valor_desconto = preco * desconto / 100
    preco_final = preco - valor_desconto
    return preco_final


# Programa principal
preco = float(input("Introduza o preço do produto: "))
desconto = float(input("Introduza a percentagem de desconto: "))

preco_final = CalcularPrecoFinal(preco, desconto)

print(f"O preço final do produto é: {preco_final:g} €")

#  Martim Silva