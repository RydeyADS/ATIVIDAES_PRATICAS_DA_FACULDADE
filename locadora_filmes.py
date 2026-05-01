# Entrada de dados
categoria = input("Digite a categoria (L, O, P, B): ").upper()
dia_locacao = int(input("Dia da locação: "))
dia_previsto = int(input("Dia previsto para devolução: "))
dia_devolucao = int(input("Dia da devolução: "))

# Preço por categoria
if categoria == "L":
    preco = 5.00
elif categoria == "O":
    preco = 4.00
elif categoria == "P":
    preco = 3.00
elif categoria == "B":
    preco = 2.00
else:
    print("Categoria inválida!")
    exit()

# Cálculo dos dias alugados
dias = dia_previsto - dia_locacao

# Valor base
valor_base = dias * preco

# Verificação de atraso
if dia_devolucao > dia_previsto:
    dias_atraso = dia_devolucao - dia_previsto
    multa = dias_atraso * (preco * 0.5)  # 50% por dia de atraso
else:
    dias_atraso = 0
    multa = 0

# Valor total
total = valor_base + multa

# Relatório
print("--- RELATÓRIO ---")
print("Categoria:", categoria)
print("Dias alugados:", dias)
print("Valor base: R$ {:.2f}".format(valor_base))
print("Dias de atraso:", dias_atraso)
print("Multa: R$ {:.2f}".format(multa))
print("Total a pagar: R$ {:.2f}".format(total))