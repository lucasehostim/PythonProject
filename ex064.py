n = 1
soma = 0
count = 0
while n != 999:
    n = int(input('Digite um número [999 para parar]: '))
    if n != 999:
        soma += n
        count += 1
print(f'Você digitou {count} números e a soma entre eles foi {soma}')