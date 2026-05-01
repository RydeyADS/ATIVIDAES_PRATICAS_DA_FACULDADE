# Recebe os valores do usuário
var1 = input("Digite o valor da primeira variável: ")
var2 = input("Digite o valor da segunda variável: ")
var3 = input("Digite o valor da terceira variável: ")
var4 = input("Digite o valor da quarta variável: ")

# Serão os valores na ordem original:
print(f"\nValores originais:")
print(f"Variável 1: {var1}")
print(f"Variável 2: {var2}")
print(f"Variável 3: {var3}")
print(f"Variável 4: {var4}")

# Inverte os valores originais, usando uma variável temporária.
temp = var1
var1 = var2
var2 = temp
temp2 = var3
var3 = var4
var4 = temp2

print(f"\nValores invertidos:")
print(f"Variável 1: {var1}")
print(f"Variável 2: {var2}")
print(f"Variável 3: {var3}")
print(f"Variável 4: {var4}")