i = int(input('Primeiro termo: '))
p = int(input('Razão da PA: '))
decimo = i + (10 - 1) * p
while i < decimo+1:
    print(i, end=' -> ')
    i += p
print('Fim')