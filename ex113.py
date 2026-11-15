def leiaint(num):
    while True:
        n = input(num)
        if n.isnumeric():
            n = int(n)
            break
        print('\033[31mErro! Digite um valor válido\033[m')
    return n

def leiafloat(num):
    while True:
        nada = 0
        ver = False
        n = str(input(num))
        if n.isnumeric():
            n = float(n)
            break
        elif n == '':
            ver = True
        else:
            for l in n:
                if l.isnumeric() or l == '.' or l == ',':
                    nada = 0
                else:
                    ver = True
        if ver == True:
            print('\033[31mErro! Digite um valor válido\033[m')
        if ver == False:
            if ',' in n:
                n = f'{n}'.replace(',', '.')
            n = float(n)
            break
    return n


try:
    n = leiaint('Digite um valor inteiro: ')
except KeyboardInterrupt:
    n = 0
    print('\n\033[31mUsuário prefiriu não digitar\033[m')
try:
    n2 = leiafloat('Digite um valor real: ')
except KeyboardInterrupt:
    n2 = 0
    print('\n\033[31mUsuário prefiriu não digitar\033[m')
print(f'O valor digitado inteiro foi {n} e o real foi {n2}')