salario = float(input('Digite o valor do seu salário: '))
if salario > 1250:
    aumento = salario + salario * 10 / 100
    print(f'Quem ganhava R${salario:.2f} com um aumento de 10% passa a ganhar R${aumento:.2f}')
if salario <= 1250:
    aumento = salario + salario * 15 / 100
    print(f'Quem ganhava R${salario:.2f} com um aumento de 15% passa a ganhar R${aumento:.2f}')