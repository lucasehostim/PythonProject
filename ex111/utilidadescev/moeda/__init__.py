def aumentar(n, p, moeda=False):
    porcentagem = n * p / 100
    if moeda == False:
        return n + porcentagem
    else:
        return f'R${n + porcentagem:.2f}'.replace('.',',')
def diminuir(n, p, moeda=False):
    porcentagem = n * p / 100
    if moeda == False:
        return n - porcentagem
    else:
        return f'R${n - porcentagem:.2f}'.replace('.',',')
def dobro(n, moeda=False):
    if moeda == False:
        return n * 2
    else:
        return f'R${n *2:.2f}'.replace('.',',')

def metade(n, moeda=False):
    if moeda == False:
        return n / 2
    else:
        return f'R${n / 2:.2f}'.replace('.',',')

def resumo(n=0, p=0, p2=0):
    s = f'R${n:.2f}'.replace('.',',')
    print('-'*30)
    print('Resumo do valor')
    print('-' * 30)
    print(f'''Preço analizado: {s}
Dobro do preço: {dobro(n,True)}
Metade do preço: {metade(n,True)}
{p}% de aumento: {aumentar(n, p, True)}
{p2}% de redução: {diminuir(n, p2, True)}''')
    print('-'*30)