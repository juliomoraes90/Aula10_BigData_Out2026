# quantidade maxima = 100kg
# informar peso total de peixes pescados no dia
# verificar se haverá multa ou não
# calcular multa de 4R$ por quilo excedente
# calcular o valor da multa automaticamente

def validacao(x):
    e = x - MAX
    m = e * MULTA
    return e, m

MAX = 100
MULTA = 4

pesca_dia = float(input('Pescados no dia em Kg: '))

if pesca_dia > MAX:
    excesso, multa = validacao(pesca_dia)
    print(f'Houve um excesso de: {excesso} kg')
    print(f'Valor da multa a pagar: R$ {multa:.2f}')
else:
    print('Pescaria dentro do limite da legislação. Não há valor excedente.')