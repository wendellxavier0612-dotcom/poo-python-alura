from livro import Livro

livro4 = Livro('O estrangeiro', 'Albert Camus', 1942)
livro5 = Livro('1984', 'George Orwell', 1949)

livro4.emprestar()

print('\nTeste do biblioteca_uso.py\n')

# exercicio 6
print(f'O livro {livro4.titulo} está {"disponível" if livro4.disponivel else "indisponível"}')

print()

# exercicio 7
ano_consulta = int(input('Digite o ano que deseja verificar disponibilidade: '))
livros_disponiveis = Livro.verificar_disponibilidade(ano_consulta)

if livros_disponiveis:
	for livro in livros_disponiveis:
		print(livro)
else:
	print('Nenhum livro para o ano especificado foi encontrado')