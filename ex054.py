from datetime import date
maior = 0
menor = 0
for c in range(1, 8):
    nascimento = int(input(f'Em que ano a {c}ª pessoa nasceu? '))
    idade = date.today().year - nascimento
    if idade >= 18:
        maior += 1
    else:
        menor += 1
print(f'Ao todo tivemos {maior} pessoas maiores de idade')
print(f'E também {menor} pessoas menores de idade')