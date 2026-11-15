def leiadinheiro(num):
    while True:
        nada = 0
        ver = False
        n = str(input(num))
        if n.isnumeric():
            n = float(n)
            break
        else:
            if n == '':
                ver = True
            for l in n:
                if l.isnumeric() or l == '.' or l == ',':
                    nada = 0
                elif type(l) == str:
                    ver = True
                elif l.isspace():
                    ver = True
                else:
                    ver = True
        if ver == True:
            print(f'\033[31mERRO! "{n}" é um preço inválido!!!!!\033[m')
        if ',' in n:
            n = f'{n}'.replace(',','.')
        if ver == False:
            n = float(n)
            break
    return n
