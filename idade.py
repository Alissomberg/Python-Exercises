n1 = int(input())
while n1 < 5 or n1 > 100:
    print('Idade deve ser maior ou igual a 5 e menor ou igual a 100')
    n1 = int(input())
n2 = int(input())
while n1 < 5 or n1 > 100:
    print('Idade deve ser maior ou igual a 5 e menor ou igual a 100')
    n2 = int(input())
n3 = int(input())
while n1 < 5 or n1 > 100:
    print('Idade deve ser maior ou igual a 5 e menor ou igual a 100')
    n3 = int(input())
maior = n1
menor = n1
if n2 > maior:
    maior=n2
if n3 > maior:
    maior = n3
if n2 < menor:
    menor=n2
if n3 < menor:
    menor = n3
if menor < n1 < maior:
    print(n1)
elif menor < n2 < maior:
    print(n2)
else:   
    print(n3)

