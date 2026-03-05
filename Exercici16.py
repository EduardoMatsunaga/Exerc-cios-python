#definição de variaveis
trabalhado = float
valor = float
percentual = float
dependentes = int
salariobruto = float
salario = float
desconto = float
salarioliquido = float
#inicio
trabalhado = float(input('Escreva a quantidade de horas trabalhadas:'))
valor = float(input('Escreva o valor por hora:'))
percentual = float(input('Escreva o percentual de desconto:'))
dependentes = int(input('Escreva o numero de dependentes:'))
salariobruto = trabalhado * valor
desconto = salariobruto * percentual
salarioliquido = salariobruto - desconto
salario = salarioliquido + dependentes
print('Salario bruto foi:', salariobruto)
print('Salario final foi:', salario)
#fim