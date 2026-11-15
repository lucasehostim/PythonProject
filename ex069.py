p18 = 0
homens = 0
mulher20 = 0
while True:
    idade = int(input('Idade: '))
    if idade > 18:
        p18 += 1
    sexo = str(input('Sexo [M/F]: ')).strip().upper()
    if sexo == 'M':
        homens += 1
    if sexo == 'F' and idade < 20:
        mulher20 += 1
    soun = str(input('Quer continuar? [S/N]: ')).strip().upper()
    if soun == 'N':
        break
print(f'''Total de pessoas com mais de 18 anos: {p18}
Ao todo temos {homens} homens cadastrados
E temos {mulher20} mulhers com menos de 20 anos.''')