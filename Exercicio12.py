#declaração de variaveis
nascimento : int
atual : int
futuro : int
idade : int
#inicio
nascimento = int(input('Escreva seu ano de nascimento:'))
atual = int(input('Escreva o ano atual:'))
idade = atual - nascimento
futuro = idade + 17
print('Idade:', idade)
print('Daqui 17 anos, voce tera:', futuro)
#fim