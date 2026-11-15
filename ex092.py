from datetime import datetime
dic = {}
nome = str(input('Nome: '))
dic['Nome'] = nome
nasc = int(input('Ano de nascimento: '))
idade = datetime.today().year - nasc
dic['Idade'] = idade
cpts = int(input('Carteira de trabalho: '))
dic['cpts'] = cpts
if cpts > 0:
    contrat = int(input('Ano de contratação: '))
    dic['Contratação'] = contrat
    salario = float(input('Salário: '))
    dic['Salário'] = salario
    dic['Aposentadoria'] = dic['Idade'] + dic['Contratação'] + 35 - datetime.now().year
    for k, v in dic.items():
        print(f'{k} tem o valor {v}')
else:
    for k, v in dic.items():
        print(f'{k} tem o valor {v}')