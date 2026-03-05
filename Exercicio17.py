#definicao de variaveis
litros = float
velocidade = float
tempo = float
distancia = float
#inicio
tempo = float(input('Escreva o tempo de viagem (horas)'))
velocidade = float(input('Escreva a velocidade media:'))
distancia = tempo * velocidade
litros = distancia / 12
print('A distancia percorrida foi de:', distancia, 'km')
print('foram gastos', litros, 'litros')
#fim
