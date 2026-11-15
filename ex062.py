i = int(input('Primeiro termo: '))
p = int(input('Razão da PA: '))
decimo = i + (10 - 1) * p
count = 0
add = 1
while add != 0:
    while i < decimo+1:
        count += 1
        print(i, end=' -> ')
        i += p
    print('Pausa')
    add = int(input('Quantos temos você quer mostrar a mais? '))
    decimo = i + (add - 1) * p
print(f'Ao todo foram {count} termos mostrados.')