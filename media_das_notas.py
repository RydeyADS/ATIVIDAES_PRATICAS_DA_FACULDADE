# Versão com tratamento de erros e validação
try:
    print("=== CÁLCULO DE MÉDIA FINAL ===\n")
    
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    nota4 = float(input("Digite a quarta nota: "))
    
    # Verifica se as notas estão no intervalo válido (0 a 10)
    notas = [nota1, nota2, nota3, nota4]
    
    for i, nota in enumerate(notas, 1):
        if nota < 0 or nota > 10:
            print(f"Erro: A nota {i} ({nota}) está fora do intervalo válido (0 a 10)")
            break
    else:
        media = sum(notas) / 4
        print(f"\nA média final do aluno é: {media:.2f}")
        
        # Exibe situação do aluno
        if media >= 7:
            print("Situação: APROVADO!")
        elif media >= 5:
            print("Situação: RECUPERAÇÃO")
        else:
            print("Situação: REPROVADO")
            
except ValueError:
    print("Erro: Digite apenas números!")