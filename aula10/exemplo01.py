def calcula_bonus(v, s):
    b = v * 0.1
    s = s + b
    return b, s

# Inicio do código
META = 12000

venda = float(input('Valor da venda R$: '))
salario = float(input('Salaário base R$: '))

if venda >= META:
    # chama a função p/ bônus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nBônus a receber R$: {bonus:.2f}')
    print(f'Salario final da receber R$: {novo_salario:.2f}')
else:
    print(f'\nSalario final da receber R$: {salario:.2f}')