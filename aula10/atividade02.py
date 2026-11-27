def soma(x, y):
    res = x + y
    return res

def sub(x, y):
    res = x - y
    return res

def mult(x, y):
    res = x * y
    return res

def div(x, y):
    res = x / y
    return res

print('''
Operações disponíveis:
[1] Soma
[2] Subtração
[3] Multiplicação
[4] Divisão
''')

operacao = int(input('Escolha a operação: '))
num1 = float(input("\nValor A: "))
num2 = float(input("\nValor B: "))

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