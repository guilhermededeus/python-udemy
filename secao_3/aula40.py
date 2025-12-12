Continuar = 1  # Inicializa como 1 para entrar no loop
while Continuar == 1:
    try:
        # Solicita o primeiro número
        N1 = input('Digite o primeiro número: ')
        N1 = float(N1)  # Converte para float
    except ValueError:
        print("Erro: O primeiro número deve ser um valor numérico!\n")
        continue  # Reinicia o loop sem pedir o segundo número

    try:
        # Solicita o segundo número
        N2 = input('Digite o segundo número: ')
        N2 = float(N2)  # Converte para float
    except ValueError:
        print("Erro: O segundo número deve ser um valor numérico!\n")
        continue

    try:
        Opcao = int(input('Escolha a operação:\n[1] Adição\n[2] Subtração\n[3] Multiplicação\n[4] Divisão\n'))

        if Opcao == 1:
            print(f'A soma entre {N1} e {N2} é {N1 + N2}')
        elif Opcao == 2:
            print(f'A subtração entre {N1} e {N2} é {N1 - N2}')
        elif Opcao == 3:
            print(f'A multiplicação entre {N1} e {N2} é {N1 * N2}')
        elif Opcao == 4:
            if N2 == 0:
                print('Erro: Divisão por zero não é permitida!')
            else:
                print(f'A divisão entre {N1} e {N2} é {N1 / N2:.2f}')
        else:
            print('Opção inválida! Escolha a operação:\n[1] Adição\n[2] Subtração\n[3] Multiplicação\n[4] Divisão\n')

    except ValueError:
        print("Erro: Digite um número válido para a operação!")

    # Pergunta se deseja continuar
    try:
        Continuar = int(input('Deseja continuar?\n[1] Sim\n[2] Não\n'))
        if Continuar != 1:
            print('Encerrando o programa...')
            break
    except ValueError:
        print("Erro: Digite 1 para continuar ou 2 para sair!")
