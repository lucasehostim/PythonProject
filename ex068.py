from random import randint
count = 0
print('-='*15)
print('   VAMOS JOGAR PAR OU ÍMPAR')
print('-='*15)
while True:
    escolha_pc = randint(0, 10)
    escolha_vc =int(input('Diga um valor: '))
    soma = escolha_pc + escolha_vc
    parouimp =str(input('Par ou ímpar? [P/I]: ')).strip().upper()
    if parouimp != 'P' and parouimp != 'I':
        parouimp = str(input('Tente novamente! [P/I]: ')).strip().upper()
    print('--' * 15)
    print(f'Você jogou {escolha_vc} e o computador jogou {escolha_pc}, o total de {soma} deu ', end='')
    if soma % 2 == 0:
        print('PAR')
        print('--' * 15)
        if parouimp == 'P':
            print('Você venceu, vamos jogar novamente...')
            print('-=' * 15)
            count += 1
        if parouimp == 'I':
            print('Você perdeu...')
            break
    if soma % 2 == 1:
        print('IMPAR')
        print('--' * 15)
        if parouimp == 'P':
            print('Você perdeu...')
            break
        if parouimp == 'I':
            print('Você venceu, vamos jogar novamente...')
            print('-=' * 15)
            count += 1
print(f'Você ganhou um total de {count} vezes!')
