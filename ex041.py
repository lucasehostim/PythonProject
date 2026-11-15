from datetime import date
nascimento = int(input('Digite o ano de nascimento: '))
idade = date.today().year - nascimento
print(f'O atleta tem {idade} anos')
if idade <= 9:
    print('Classificação: Mirin')
elif idade <= 14:
    print('Classificação: Infantil')
elif idade <= 19:
    print('Classficação: Junior')
elif idade <= 25:
    print('Classificação: Sênior')
elif idade > 25:
    print('Classficação: Master')