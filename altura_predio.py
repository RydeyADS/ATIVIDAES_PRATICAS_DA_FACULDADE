try:
    altura_andar = float(input("Digite a altura de um andar (em metros): "))
    quantidade_andares = int(input("Digite a quantidade de andares: "))
    
    if altura_andar <= 0 or quantidade_andares <= 0:
        print("Por favor, digite valores positivos!")
    else:
        altura_total = altura_andar * quantidade_andares
        print(f"A altura total do edifício é: {altura_total} metros")
        
except ValueError:
    print("Erro: Digite números válidos!")