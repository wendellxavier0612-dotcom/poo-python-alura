class Pessoa:
	pessoas = []
	def __init__(self, nome, idade, profissao):
		self.nome = nome
		self.idade = int(idade)
		self.profissao = profissao
		Pessoa.pessoas.append(self)

	def __str__(self):
		return f'{self.profissao}'
	
	@property
	def saudacao(self):
		return f'Olá, {self.profissao}'
	
	def aniversario(self):
		self.idade += 1
		print(f'O(a) {self.nome} tem {self.idade} anos')

pessoa1 = Pessoa('Maria', 20, 'Professora')

pessoa1.aniversario()
print()
print(pessoa1.saudacao)