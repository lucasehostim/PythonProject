import math
n = int(input('Digite um número inteiro: '))
escolha = int(input('''Escolha uma das bases para conversão
[ 1 ] converter para BINÁRIO
[ 2 ] converter para OCTAL
[ 3 ] converter para HEXADECIMAL
Sua opção: '''))
if escolha == 1:
    convertido = bin(n)
    escolha = 'BINÁRIO'
if escolha == 2:
    convertido = oct(n)
    escolha = 'OCTODECIMAL'
if escolha == 3:
    convertido = hex(n)
    escolha = 'HEXADECIMAL'
print(f'{n} convertido para {escolha} é igual a {convertido[2::]}')
