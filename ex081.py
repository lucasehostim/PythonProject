lista = []
count = 0
soun = ''
while soun != 'N':
    n = int(input('Digite um valor: '))
    lista.append(n)
    count += 1
    soun = str(input('Quer continuar? [S/N]: ')).strip().upper()
lista.sort(reverse=True)
print(f'''Você digitou {count} elementos
Os valores em ordem decrescente foram {lista}''')
if 5 in lista:
    print('O valor 5 foi encontrado na lista')
if 5 not in lista:
    print('O valor 5 não faz parte da lista')