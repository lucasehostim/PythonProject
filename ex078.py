lista = []
maior = 0
menor = 9999999999999999
for c in range(0, 5):
    n = int(input(f'Digite um valor para a posição {c}: '))
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    lista.append(n)
print(f'Você digitou os valores {lista}')
print(f'O maior valor digitado foi {maior} nas posições ', end='')
for k, i in enumerate(lista):
    if i == maior:
        print(k, end='...')
print()
print(f'O menor valor digitado foi {menor} nas posições ',end='')
for k, i in enumerate(lista):
    if i == menor:
        print(k, end='...')