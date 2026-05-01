# Entrada de dados
produto = input("Digite o nome do produto: ")
valor_unitario = float(input("Digite o valor unitário: "))
quantidade = int(input("Digite a quantidade: "))

# Cálculo do valor total sem desconto
total = valor_unitario * quantidade

# Aplicação do desconto
if quantidade <= 5:
    desconto = 0
elif quantidade <= 10:
    desconto = 0.10
elif quantidade <= 20:
    desconto = 0.20
else:
    desconto = 0.30

# Cálculo do valor final com desconto
valor_final = total - (total * desconto)

# Saída de dados
print("Produto:", produto)
print("Valor total sem desconto: R$", total)
print("Valor a pagar com desconto: R$", valor_final)