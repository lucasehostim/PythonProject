n = 0
count = 0
numeros = 0
maior = 0
menor = 99999999999999
continuar = ''
while continuar != 'N':
    n = int(input('Digite um número: '))
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    count += 1
    numeros += n
    continuar = str(input('Quer continuar? [S/N]: ')).upper().strip()
media = numeros / count
print(f'Você digitou {count} numeros e a média foi {media}')
print(f'O maior valor digitado foi {maior} e o menor foi {menor}')
