a = float(input('Primeiro segmento: '))
b = float(input('Segundo segmento: '))
c = float(input('Terceiro segmento: '))
if a + b > c and a + c > b and b + c > a:
    if a == b and b == c and c == a:
        print('A soma dos três lados podem formar um triângulo Equilátero')
    elif a == b or b == c or c == a:
        print('A soma dos três lados podem formar um triângulo Isosceles')
    elif a != b and b != c and c != a:
        print('A soma dos três lados podem formar um triângulo Escaleno')
else:
    print('O triângulo é impossível')