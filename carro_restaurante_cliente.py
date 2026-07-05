class Carro:
	carros = []

	def __init__(self, modelo, cor, ano):
		self.modelo = modelo
		self.cor = cor
		self.ano = int(ano)
		Carro.carros.append(self)

	def __str__(self):
		return f'{self.modelo} | {self.cor}'
	
	def listar_carros():
		for carro in Carro.carros:
			print(f'{carro.modelo} | {carro.cor} | {carro.ano}')

class Restaurante:
	restaurantes = []

	def __init__(self, nome, categoria, endereco, telefone):
	
		self.nome = nome
		self.categoria = categoria
		self.endereco = endereco
		self.telefone = telefone
		self.ativo = False
		Restaurante.restaurantes.append(self)

	def __str__(self):
		return f'{self.nome} | {self.categoria}'

class Cliente:
	clientes = []
	def __init__(self, nome, cpf, telefone, endereco):
		self.nome = nome
		self.cpf = cpf
		self.telefone = telefone
		self.endereco = endereco
		self.cadastro = 'Ativo'
		Cliente.clientes.append(self)

	def __str__(self):
		return f'{self.nome} | {self.cpf} | {self.telefone} | {self.endereco}'
	
	def listar_clientes_cadastrados():
		for cliente in Cliente.clientes:
			print(f'{cliente.nome} | {cliente.cpf} | {cliente.telefone} | {cliente.endereco} | Status: {cliente.cadastro}')
	

carro1 = Carro("Gol", "Vermelho", 2004)

restaurante1 = Restaurante("Guacamole", "Mexicana", "Barra Sul", "(99) 99999-9999")

cliente1 = Cliente('Helen', '01234567890', '(01) 234567890', 'Rua 0')
cliente2 = Cliente('Lucas', '12345678901', '(12) 345678901', 'Rua 1')
cliente3 = Cliente('Maria', '23456789012', '(23) 456789012', 'Rua 2')


Carro.listar_carros()

print('Testando a impressão do nome e categoria do restaurante a seguir: \n')
print(restaurante1)

print('Testando lista dos clientes cadastrados: \n')
Cliente.listar_clientes_cadastrados()