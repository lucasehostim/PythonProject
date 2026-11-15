sexo = str(input('Digite seu sexo [M/F]: ')).strip().upper()
while sexo != 'M' and sexo != 'F':
    sexo = str(input('Dados inválidos, por favor digite seu sexo: ')).strip().upper()
print(f'Sexo {sexo} registrado com sucesso!')