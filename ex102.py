def fatorial(x,show=False):
    f = 1
    for c in range(x,0,-1):
        f *= c
    if show == True:
        print(x,end=' ')
        for c in range(x-1,0,-1):
            print(f'x {c}', end=' ')
        print('=',end=' ')
    return f

print(fatorial(5))