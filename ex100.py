def sorteia(lst):
    sorteados = []
    import random
    for c in range(5):
        sorteados.append(random.choice(lst))
    print('Sorteando 5 valores da lista: ', end= '')
    for i in sorteados:
        print(i, end=' ')
    print('Pronto!')
    return sorteados
def somapar(lst):
    par = 0
    for i in lst:
        if i % 2 == 0:
            par += i
    print(f'Somando os valores pares de {lst}, temos {par}')
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
somapar(sorteia(lista))
