v = 0
valores = 0
for c in range(1, 500, 2):
    if c % 3 == 0:
        v += c
        valores += 1
print(f'A soma de todos os {valores} solicitados foi {v}.')