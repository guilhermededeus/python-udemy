"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 
"""

Entrada = input('Digite seu nome: ')
Nome = len(Entrada)

if Nome <=4:
    print('Seu nome é curto.')
elif 5 <= Nome <= 6:
    print('Seu nome é normal.')
elif Nome > 6:
    print('Seu nome é muito grande')
