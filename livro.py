class Livro:
	livros = []

	def __init__(self, titulo, autor, ano_publicacao):
		self.titulo = titulo
		self.autor = autor
		self.ano_publicacao = int(ano_publicacao)
		#exercicio 1
		self.disponivel = True
		Livro.livros.append(self)
	
	def __str__(self):
		return f'{self.titulo} | {self.autor} | {self.ano_publicacao}'
	
	def emprestar(self):
		self.disponivel = False

	@staticmethod
	def verificar_disponibilidade(ano):
		disponiveis = [livro for livro in Livro.livros
					   if livro.ano_publicacao == ano and livro.disponivel]
		return disponiveis


if __name__ == '__main__':
	#instâncias
	livro1 = Livro('Dom Quixote', 'Miguel de Cervantes', 1605)
	livro2 = Livro('Guerra e Paz', 'Liev Tolstói', 1869)
	livro3 = Livro('Cem Anos de Solidão', 'Gabriel García Márquez', 1967)

	livro3.emprestar()

	#exercicio 2
	print(livro1)
	print(livro2)

	print()
	# exercicio 3
	if livro3.disponivel == False:
		print(f'O livro: {livro3} está indisponível.')
	else:
		print(f'O livro: {livro3} está disponível.')

	print()
	# exercicio 4
	ano_consulta = int(input('Digite o ano que deseja verificar disponibilidade: '))
	livros_disponiveis = Livro.verificar_disponibilidade(ano_consulta)

	if livros_disponiveis:
		for livro in livros_disponiveis:
			print(f'{livro.titulo} | {livro.autor} | {livro.ano_publicacao} está disponível')
	else:
		print('Nenhum livro para o ano especificado foi encontrado')