ced50 = 0
ced20 = 0
ced10 = 0
ced5 = 0
ced1 = 0
valor = int(input('Qual o valor a sacar? R$'))
while True:
    if valor >= 50:
        ced50 += 1
        valor -= 50
    elif valor >= 20:
        ced20 += 1
        valor -= 20
    elif valor >= 10:
        ced10 += 1
        valor -= 10
    elif valor >= 5:
        ced5 += 1
        valor -= 5
    elif valor >= 1:
        ced1 += 1
        valor -= 1
    if valor == 0:
        break
if ced50 > 0:
    print(f'Total de {ced50} cedulas de R$50')
if ced20 > 0:
    print(f'Total de {ced20} cedulas de R$20')
if ced10 > 0:
    print(f'Total de {ced10} cedulas de R$10')
if ced5 > 0:
    print(f'Total de {ced5} cedulas de R$5')
if ced1 > 0:
    print(f'Total de {ced1} cedulas de R$1')