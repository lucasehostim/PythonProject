v = int(input('Qual a velocidade do carro? '))
if v > 80:
    multa = float((v - 80) * 7)
    print('Multado! você excedeu o limite permitido que é de 80Km/h')
    print(f'Você deve pagar uma multa de R${multa:.2f}')
else:
    print('Tenha um bom dia, dirija com segurança!')