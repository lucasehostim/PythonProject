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