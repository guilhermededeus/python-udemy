Nome = input("Digite seu nome: ")
Idade = input("Digite sua idade: ")

if Nome and Idade:
    print(f'Seu nome é {Nome}.')
    print(f'Seu nome invertido é {Nome[::-1]}.')
    if ' ' in Nome:
        print('Seu nome contém espaço.')
        print(f'Seu nome contém {Nome.count(' ')} espaços.')
    else:
        print('Seu nome não contém espaço.')
    print(f'Seu nome tem {len(Nome)} letras.')
    print(f'A primeira letra do seu nome é {Nome[0]}.')
    print(f'A última letra do seu nome é {Nome[-1]}.')
else:
    print('Desculpe, você deixou campos vazios.')

