nome = input('Digite seu nome:')
idade = int(input('Digite sua idade:'))
sexo =  input('digite 1 para masculino e 2 para feminino:')
altura =float( input('Digite sua altura:'))

ehHomem=sexo==1
ehMaior=idade>=18
ehAlto=altura>=1.70

naopodeentrar=ehHomem && not ehAlto
podeEntrar = ehMaior && ehAlto

if podeEntrar:
 	 print('Nao pode entrar')
else:
	print('Pode entrar')

