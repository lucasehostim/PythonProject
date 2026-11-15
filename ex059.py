from time import sleep
escolha = 1
n1 = int(input('Digite o primeiro número: '))
maior = n1
n2 = int(input('Digite o segundo número: '))
if n2 > maior:
    maior = n2
while True:
    escolha = int(input('''[ 1 ] somar
[ 2 ] multiplicar
[ 3 ] maior
[ 4 ] novos números
[ 5 ] sair do programa
Sua escolha: '''))
    if escolha == 1:
        print(f'A soma entre {n1} + {n2} é {n1+n2}')
    if escolha == 2:
        print(f'O resultado de {n1} x {n2} é {n1*n2}')
    if escolha == 3:
        print(f'Entre {n1} e {n2} o maior valor é {maior}')
    if escolha == 4:
        n1 = int(input('Primeiro valor: '))
        maior = n1
        n2 = int(input('Segundo valor: '))
        if n2 > maior:
            maior = n2
    if escolha == 5:
        print('Finalizando...')
        sleep(1)
        break
    if escolha != 1 and escolha != 2 and escolha != 3 and escolha != 4 and escolha != 5:
        print('Erro! tente novamente')