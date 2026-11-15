def leiaint(num):
    while True:
        n = input(num)
        if n.isnumeric():
            n = int(n)
            break
        else:
            print('\033[31mERRO! Digite apenas números inteiros!\033[m')
    return n

def leianome(msg):
    while True:
        ver = True
        txt = input(msg)
        if txt == '':
            ver = False
        for l in txt:
            if l.isnumeric():
                ver = False
            if l == '.' or l == ',' or l == '=' or l == ';' or l == ':' or l == '-' or l == '@' or l == '#' or l == '!' or l == '?' or l == '$':
                ver = False
        if ver == False:
            print('\033[31mERRO! Digite um nome válido!\033[m')
        else:
            txt = txt.strip().title()
            break
    return txt

def titulo(txt):
    print('-' * 30)
    print(f'{txt:^30}')
    print('-' * 30)