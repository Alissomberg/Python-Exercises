sexo = input('Informe o sexo da pessoa: ').strip().upper()
while sexo not in 'MF':
    print('Sexo inválido! Por favor insira novamete')
    sexo = input('Informe o sexo da pessoa: ').strip().upper()