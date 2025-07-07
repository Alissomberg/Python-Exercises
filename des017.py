from math import hypot
c1 = float(input('Digite o comprimento do cateto oposto '))
c2 = float(input('Digite o comprimento do cateto adjacente '))
h= hypot(c1,c2)
print('O comprimento da hipotenusa é {} '.format(h))