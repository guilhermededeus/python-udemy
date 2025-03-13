"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""

Entrada = input('Digite um número inteiro: ')

try:
    Numero = int(Entrada)

    if Numero % 2 == 0:
        print(f'{Numero} é par')
    else:
        print(f'{Numero} é ímpar')

except:
    print('Não é um número inteiro!')

