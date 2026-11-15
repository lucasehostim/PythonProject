lista = []
dic = {}
soun = 0
count = 0
idades = 0
while soun != 'N':
    soun = 0
    nome = str(input('Nome: ')).capitalize().strip()
    dic['Nome'] = nome
    sexo = str(input('Sexo: ')).strip().upper()
    while sexo != 'M' and sexo != 'F':
        sexo = str(input('Erro! Digite apenas M ou F : ')).strip().upper()
    dic['Sexo'] = sexo
    idade = int(input('Idade: '))
    idades += idade
    dic['Idade'] = idade
    lista.append(dic.copy())
    count += 1
    soun = str(input('[S/N]: ')).strip().upper()
    while soun != 'S' and soun != 'N':
        soun = str(input('Erro! Digite apenas S ou N: ')).strip().upper()
    dic.clear()
mediaidade =idades / count
print(f'A) Ao todo temos {count} pessoas cadastradas')
print(f'B) A média de idade é de {mediaidade} anos')
print(f'C) As mulheres cadastradas foram: ', end='')
for i in lista:
    if i['Sexo'] == 'F':
        print(i['Nome'], end=' ')
print()
print(f'D) Lista das pessoas que estão acima da média:')
for i in lista:
    if i['Idade'] > mediaidade:
        print(f'Seu nome é {i['Nome']} do sexo {i['Sexo']} tendo {i['Idade']} anos...')
print('<<ENCERRADO>>')