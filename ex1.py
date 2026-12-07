nome = input('Digite seu nome:')
idade = int(input('Digite sua idade:'))
sexo =  input('digite seu sexo:')
altura =float( input('Digite sua altura>'))

podeEntrar = idade >= 18 and altura  >=1.70

if podeEntrar:
 	 print('Nao pode entrar')
else:
	print('Pode entrar')

