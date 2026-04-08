salario = int(input("Coloque seu salário: "))
porcentagem = int(input("Qual a porcentagem do salário? "))
aumentosalarial = salario + (salario * (porcentagem/100) )
print(f'Seu aumento salarial foi de {aumentosalarial}')
