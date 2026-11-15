import math
n = int(input('Digite um ângulo: '))
s = math.sin(math.radians(n))
c = math.cos(math.radians(n))
t = math.tan(math.radians(n))
print(f'''O ângulo de {n} tem o seno de {s:.2f}
O ângulo de {n} tem o cosseno de {c:.2f}
O ângulo de {n} tem a tangente de {t:.2f}''')