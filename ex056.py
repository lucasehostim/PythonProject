maior = 0
nomemaior = '"não existe"'
idades = 0
mulhermenor = 0
for c in range(1, 5):
    print(f'----- {c} Pessoa -----')
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    idades += idade
    sexo = str(input('Sexo [M/F]: ')).upper().strip()
    if sexo == 'M' and idade > maior:
        maior = idade
        nomemaior = nome
    if sexo == 'F' and idade < 20:
        mulhermenor += 1
print(f'''A média de idade do grupo é de {idades / 4} anos.
O homem mais velho tem {maior} e se chama {nomemaior}.
Ao todo são {mulhermenor} mulheres com menos de 20 anos.''')


