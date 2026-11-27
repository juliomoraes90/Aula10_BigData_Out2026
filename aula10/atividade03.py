# Importando Bibliotecas
import random   # Numeros aleatorios
import subprocess   # Processos
from auxiliar.operacoes import soma, sub, mult, div

subprocess.run('cls', shell=True)

num1 = random.randint(10, 100)
num2 = random.randint(1, 10)

print('''
Operações disponíveis:
[1] Soma
[2] Subtração
[3] Multiplicação
[4] Divisão
''')
print(f'Número A:{num1} - Número B: {num2}')

operacao = int(input('Escolha a operação: '))

match operacao:
    case 1:
        res = soma(num1, num2)
    case 2:
        res = sub(num1, num2)
    case 3:
        res = mult(num1, num2)
    case 4:
        res = div(num1, num2)
    case _:
        res = 'Operação inexistente'

print(f'\nResultado: {res}')