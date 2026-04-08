valor1 = float(input("Número 1: "))
valor2 = float(input("Número 2: "))
valor3 = float(input("Número 3: "))

if valor1 > valor2:
    if valor1 > valor3:
            print(f'O valor mais alto é o primeiro {valor1}')
    else:
             print(f'O valor mais alto é o terceiro {valor3}')
else: 
    print(f'O valor mais alto é o segundo {valor2}')


