#declarar variaveis
x: int 
y: int 
troca: int 
#inicio
x = int(input('Escreva o valor de x:'))
y = int(input('Escreva o valor de y:'))
troca = x
x = y
y = troca
print('Valor trocado de x:',x)
print('Valor trocado de y:',y)
#fim