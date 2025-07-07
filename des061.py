'''a1 = float(input('A1: '))
r = float(input('Razão: '))
a10 = a1 + 9*r
while a1 <= a10:
    print(a1)
    a1 += r
escolha = int(input('Quantos mais termos você quer? '))
while escolha != 0:
    for c in range(escolha):
        print(a1)
        a1 += r
    escolha = int(input('Quantos mais termos você quer? '))'''

a1 = float(input('A1: '))
r = float(input('Razão: '))
n = 1
while n <=10:
    print(f'{n:<2}º termo: {a1:<2.2f}')
    a1 += r
    n += 1
escolha = int(input('Quanto mais termos quer? '))
while escolha != 0:
    for c in range(escolha):
        print(f'{n:<2}º termo: {a1:<2.2f}')
        a1 += r
        n += 1
    escolha = int(input('Quanto mais termos quer? '))
