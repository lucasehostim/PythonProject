def aumentar(n, p):
    porcentagem = n * p / 100
    return n + porcentagem

def diminuir(n, p):
    porcentagem = n * p / 100
    return n - porcentagem

def dobro(n):
    return n * 2

def metade(n):
    return n / 2

def moeda(n=0, moeda='R$'):
    return f'{moeda}{n:.2f}'.replace('.',',')