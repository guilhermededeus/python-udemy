Nome = input('Digite seu nome: ')
Indice = 0
Novo_Nome = ''

while Indice < len(Nome):
    letra = Nome[Indice]
    Novo_Nome += f'*{letra}'
    Indice += 1

Novo_Nome += '*'
print(Novo_Nome)