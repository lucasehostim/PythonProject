count = 0
n = 0
numeros = 0
while True:
    n = int(input('Digite um número[999 para parar]: '))
    if n == 999:
        break
    numeros += n
    count += 1
print(f'A soma dos {count} valores foi {numeros}')