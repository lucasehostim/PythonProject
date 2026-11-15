import random
lista = []
sorteados = []
for c in range(1, 61):
    lista.append(c)
jogos = int(input('Quantos jogos você quer que eu sorteie? '))
for c in range(1, jogos+1):
    listacopy = lista[:]
    for s in range(0, 7):
        n = random.choice(listacopy)
        sorteados.append(n)
        listacopy.remove(n)
    print(f'Jogo {c}: {sorteados}')
    sorteados.clear()
    listacopy.clear()


