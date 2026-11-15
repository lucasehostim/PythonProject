pessoas = []
pessoastemp = []
maior = 0
menor = 999999999999
soun = ''
count = 0
while soun != 'N':
    nome = str(input('Nome: '))
    peso = float(input('Peso: '))
    if peso > maior:
        maior = peso
    if peso < menor:
        menor = peso
    pessoastemp.append(nome)
    pessoastemp.append(peso)
    pessoas.append(pessoastemp[:])
    pessoastemp.clear()
    count += 1
    soun = str(input('Quer continuar? [S/N]: ')).strip().upper()
print(f'Ao todo foram cadastradas {count} pessoas')
print(f'O maior peso foi de {maior}Kg. Peso de ', end='')
for p in pessoas:
    if p[1] == maior:
        print(p[0], end=' ')
print()
print(f'O menor peso foi de {menor}Kg. Peso de ', end='')
for p in pessoas:
    if p[1] == menor:
        print(p[0], end=' ')