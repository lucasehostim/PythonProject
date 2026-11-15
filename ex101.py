def voto(ano):
    from datetime import date
    idade = date.today().year - ano
    if idade < 16:
        return 'NÃO VOTA'
    elif idade >= 16 and idade <18:
        return 'VOTO OPCIONAL'
    elif idade >= 18 and idade < 65:
        return 'VOTO OBRIGATORIO'
    elif idade >= 65:
        return 'VOTO OPCIONAL'
n = int(input('Em que ano você nasceu? '))
from datetime import date
idade = date.today().year - n
print(f'Com {idade} anos: {voto(n)}')
