from
data = []
dic = {}
while True:
    dado.titulo('MENU PRINCIPAL')
    print('1 - Ver Pessoas Cadastradas')
    print('2 - Cadastrar nova Pessoa')
    print('3 - Sair do Sistema')
    print('-'*30)
    opcao = dado.leiaint('Sua opção: ')
    if opcao == 1:
        dado.titulo('opção 1')
        print(data2)
    elif opcao == 2:
        dado.titulo('opção 2')
        nome = dado.leianome('Nome: ')
        idade = dado.leiaint('Idade: ')
        dic['Nome'] = nome
        dic['Idade'] = idade
        data.append(dic.copy())
        dic.clear()
        print(f'Novo registro de {nome} foi adicionado!')
    elif opcao == 3:
        dado.titulo('Saindo do sistema...Até logo')
        break
    else:
        print('\033[31mDigite uma opção válida!\033[m')