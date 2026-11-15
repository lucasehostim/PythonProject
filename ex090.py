dic = {}
nome = str(input('Nome: '))
media = float(input('Media: '))
dic['Nome'] = nome
dic['Média'] = media
if media < 7:
    dic['Situação'] = 'Recuperação'
if media >= 7:
    dic['Situação'] = 'Aprovado'
print('-='*20)
for k, n in dic.items():
    print(f'{k} é {n}')