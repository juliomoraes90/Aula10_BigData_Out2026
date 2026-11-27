import random
import subprocess
from auxiliar.funcoes import doubleit, tripleit, squareit

subprocess.run('cls', shell=True)
valor = random.randint(1, 99)

print(valor)

print('''\n
[2] Dobro
[3] Triplo
[4] Quadrado
''')

opcao = int(input('Escolha a operação desejada: '))

match opcao:
    case 2:
        res = doubleit(valor)
        # print(f'Dobro: {result_dobro}')
    case 3:
        res = tripleit(valor)
        # print(f'Triplo: {result_triple}')
    case 4:
        res = squareit(valor)
        # print(f'Quadrado: {result_square}')
    case _:
        res = 'Opção inválida'

print(f'Resultado: {res}')