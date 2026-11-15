def maior(*num):
    maior = 0
    count = 0
    print('-='*20)
    print('Analizando os valores passados...')
    for i in num:
        count += 1
        if i > maior:
            maior = i
    for i in num:
        print(f'{i}', end= ' ')
    print(f'Foram informados, {count} valores ao todo.')
    print(f'O maior valor informado foi {maior}.')
maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()