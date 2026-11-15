def leiaint(msg):
    while True:
        msg = input('Digite número: ')
        if msg.isnumeric():
            msg = int(msg)
            break
        else:
            print(f'\033[31mERRO! DIGITE APENAS NÚMEROS!\033[m')
    return msg

n = leiaint('Digite um número: ')
print(f'Você acabou de digitar o número {n}')