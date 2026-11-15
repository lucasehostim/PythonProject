d = int(input('Quantos dias o carro rodou? '))
km = float(input('Quantos km rodou? '))
vt = (d * 60) + (km * 0.15)
print(f'O total a pagar é R${vt:.2f}')
