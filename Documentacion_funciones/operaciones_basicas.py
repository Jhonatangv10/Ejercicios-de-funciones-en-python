def operaciones_basicas(a, b):
	"""
	Realiza operaciones basicas entre dos numeros.

	:param a: (int o float) Primer numero
	:param b: (int o flaot) Segundo numero
	:return: Una tupla con los resultados de las operaciones.
			- suma(int o float): Suma de a y b
			- resta(int o float): Resta de a y b
			- multiplicacion(int o float): Producto de a y b
			- Division(float): Cociente de a dividio por b(si b no es 0)
			
	"""

	suma = a + b 
	resta = a - b 
	multiplicacion = a * b 
	division = a / b 
	return suma, resta, multiplicacion, division


resultados = operaciones_basicas(8, 4)
print(resultados)

help(operaciones_basicas)
#print(operaciones_basicas.__doc__)
