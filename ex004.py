p = input('Digite algo: ')
print(f'''O tipo primitivo desse valor é: {type(p)}
Só tem espaços? {p.isspace()}
É um número? {p.isnumeric()}
É alfabético? {p.isalpha()}
É alfanumérico? {p.isalnum()}
Está em maiúsculas? {p.isupper()}
Está em minusculas? {p.islower()}
Está capitalizada? {p.istitle()}''')
