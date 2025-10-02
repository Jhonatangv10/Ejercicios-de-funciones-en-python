# **kwargs
def imprimir_info(**info):
	print(info)
	for clave, valor in info.items():
		print(f"{clave}: {valor}")



imprimir_info(nombre="Jhonatan", edad=26, ciudad="San Luis")
