vdc = float(input('Qual é o valor da casa? R$ '))
salario = float(input('Qual é o seu salário? R$ '))
anos = int(input('Em quantos anos deseja pagar? '))
prestacao = vdc / anos / 12
salario30p = salario * 30 / 100
print(f'Para pagar uma casa de R${vdc:.2f} em {anos} anos a prestação será de R${prestacao:.2f}')
if prestacao > salario30p:
    print('Emprestimo negado!')
else:
    print('Acesso aprovado!')