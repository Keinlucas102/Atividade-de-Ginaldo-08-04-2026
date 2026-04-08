produto = int(input('Qual o preço da mercadoria? '))
desconto = int(input('Qual o valor do desconto? '))
valordoDesconto = (produto * (desconto/100))
descontoAplicado = produto - valordoDesconto
print(f' O valor do desconto foi de {valordoDesconto} reais, e o valor do desconto já aplicado foi de {descontoAplicado} reais')