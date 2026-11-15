from datetime import date
nascimento = int(input('Digite o ano de nascimento: '))
idade = date.today().year - nascimento
alistamentofuturo = nascimento + 18
alistamentodata = 18 - idade
print(f'Você nasceu em {nascimento} tem {idade} anos em {date.today().year}.')
if idade == 18:
    print('Você tem que se alistar este ano!')
if idade < 18:
    alistamentodata = 18 - idade
    print(f'Você terá que se alistar daqui a {alistamentodata} anos em {alistamentofuturo}')
if idade > 18:
    alistamentodata = str(alistamentodata)
    print(f'Você tinha que ter se alistado a {alistamentodata[1:]} anos em {alistamentofuturo}')