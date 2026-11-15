lista = []
ex = str(input('Digite a expressão: '))
for i in ex:
    if i == '(':
        lista.append(i)
    if i == ')':
        if '(' in lista:
            lista.pop()
        elif not '(' in lista:
            lista.append(')')
if len(lista) == 0:
    print('Expressão válida')
elif len(lista) > 0:
    print('Expressão inválida')

