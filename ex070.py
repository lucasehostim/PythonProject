menor = 9999999999999999
nomemenor = ''
total = 0
prod1000 = 0
while True:
    nome = str(input('Nome do Produto: '))
    preco = float(input('Preço R$: '))
    total += preco
    if preco < menor:
        menor = preco
        nomemenor = nome
    if preco > 1000:
        prod1000 += 1
    soun = str(input('Quer continuar? [S/N]: ')).strip().upper()
    if soun == 'N':
        break
print(f'''O total da compra foi R${total:.2f}
temos {prod1000} produtos custando mais de R$1000.00
O produto mais barato foi {nomemenor} que custa R${menor:.2f}''')