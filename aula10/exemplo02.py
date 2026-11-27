import random
import subprocess

def doubleit(x):
    res = x * 2
    return res

def tripleit(x):
    res = x * 3
    return res

def squareit(x):
    res = x ** 2
    return res

# valor = float(input('Insira valor: '))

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