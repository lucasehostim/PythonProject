d = float(input('Distância em metros: '))
print(f'''A medida de {d} corresponde a:
{d/1000}km
{d/100}hm
{d/10}dam
{d*10:.0f}dm
{d*100:.0f}cm
{d*1000:.0f}mm
''')