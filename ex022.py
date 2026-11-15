nome = str(input('Digite Seu Nome Completo: '))
print('Analisando o Seu nome...')
print(f'''Seu nome em maíusculas é {nome.upper()}
Seu nome em minúsculas é {nome.lower()}
Seu nome ao todo tem {len(nome)} letras
Seu primeiro nome é {nome.split()[0]}''')