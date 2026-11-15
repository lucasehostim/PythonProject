lista = [0, 1, 1]
n = int(input('Digite um número: '))
s = 0
if n == 0:
    lista.pop()
    lista.pop()
    lista.pop()
if n == 1:
    lista.pop()
    lista.pop()
if n == 2:
    lista.pop()
for c in lista:
    print(c, end=' -> ')
while len(lista) < n:
    s = lista[-2] + lista[-1]
    print(s, end= ' -> ')
    lista.append(s)
print('Fim')
