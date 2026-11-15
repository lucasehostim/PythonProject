lista = []
soun = ''
while soun !='N':
    n = int(input('Digite um valor: '))
    if n not in lista:
        lista.append(n)
        print('Valor adicionado com sucesso...')
    elif n in lista:
        print('Valor duplicado! não vou adicionar...')
    else:
        print('ERRO! tente novamente...')
    soun = str(input('Quer continuar? [S/N]: ')).strip().upper()
    while soun != 'S' and soun != 'N':
        soun = str(input('ERRO! Digite apenas S ou N:')).strip().upper()
print(f'Você digitou os valores {lista}')