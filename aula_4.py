# nome = input("Digite seu nome: ")
# print (f"Bem-vindo {nome}")

# n1 = int(input("Digite um número: "))
# n2 = int(input("Digite outro número: "))
# print(f"A soma de {n1} com {n2} é {n1+n2}")

nome = input("Informe o nome do produto: ")
preco = float(input("Informe o preço: "))
qntdd = float(input("Informe a quantidade: "))
print (f"\n-----RECIBO-----\nProduto: {nome}\nQuantidade: {qntdd:.0f}\nPreço: R${preco*qntdd:.2f}")