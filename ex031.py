km = float(input('Qual é a distância da sua viagem? '))
if km > 200:
    preco = km * 0.45
else:
    preco = km * 0.50
print(f'Você está preste a começar uma viagem de {km}Km')
print(f'E o preço da sua passagem será de R${preco:.2f}')