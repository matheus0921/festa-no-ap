nome = input('Digite seu nome:')
idade = int(input('Digite sua idade:'))
sexo =  input('digite 1 para masculino e 2 para feminino:')
altura =float( input('Digite sua altura:'))

ehMaior=idade>=18
ehHomem=sexo==1
ehAlto=altura>=1.70


if ehMaior:
	if ehHomem:
		if ehAlto:
 	 		print('Pode entrar')
		else:
			print('homem menor q 170 nao pode entrar')
	else:
		print('Pode entar')
else:
	print('nao pode entrar')

