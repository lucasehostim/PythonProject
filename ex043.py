peso = float(input('Qual é o seu peso? '))
altura = float(input('Qual é a sua altura? '))
imc = peso / (altura * altura)
print(f'O imc dessa pessoa é {imc:.1f}')
if imc < 18.5:
    print('Abaixo do peso')
if imc >= 18.5 and imc < 25:
    print('Peso ideal')
if imc >= 25 and imc < 30:
    print('Sobrepeso')
if imc >= 30 and imc <= 40:
    print('Obesidade')
if imc > 40:
    print('Obesidade Morbida')