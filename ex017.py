from math import hypot
n1 = float(input('Comprimento do cateto oposto: '))
n2 = float(input('Comprimento do cateto adjacente: '))
n3 = hypot(n1, n2)
print(f'A hipotenusa vai medir {n3:.2f}.')