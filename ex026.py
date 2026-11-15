n = str(input('Digite uma frase: ')).strip().upper()
print(f'A letra "A" apareceu {n.count('A')} vezes')
print(f'A primeira letra "A" apareceu na posição {n.find('A')+1}')
print(f'A última letra "A" apareceu na posição {n.rfind('A')+1}')