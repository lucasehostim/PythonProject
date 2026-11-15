frase = str(input('Digite uma frase: ')).upper().strip()
frase.split()
fraselista = []
listareversa = []
count = -1
for l in frase:
    if l != ' ':
        fraselista.append(l)
        listareversa.append(frase[count])
        count += -1
print(f'O inverso de {frase} é ', end='')
for c in listareversa:
    print(c, end='')
print()
if fraselista == listareversa:
    print('A frase digitada é um palíndromo!')
else:
    print('A frase digitada não é um palíndromo!')