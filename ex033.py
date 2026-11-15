menor = 999999999999999999999
maior = 0
for c in range(0, 3):
    n = int(input('Primeiro valor: '))
    if n > maior:
        maior = n
    if n < menor:
        menor = n
print(f'O maior valor foi {maior} e o menor valor foi {menor}')
