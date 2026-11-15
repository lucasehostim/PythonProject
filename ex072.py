numeros = ('Zero', 'Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez', 'Onze', 'Doze', 'Treze', 'Quatorze', 'Quinze', 'Desesseis', 'Desessete', 'Dezoito', 'Dezenove', 'Vinte')
numero = int(input('Digite um número de 0 a 20: '))
while numero > 20 or numero < 0:
    numero = int(input('ERRO! digite um número de 0 a 20: '))
print(f'Você digitou o número {numeros[numero]}')