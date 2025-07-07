# Arquivo des064.py
a1 = float(input('Informe o 1º termo da PA: '))
r = float(input('Informe a razão da PA: '))
n = 1
while n <=10:
    print(f'{n:>2}º termo: {a1:<2}')
    a1 = a1 + r
    n += 1

