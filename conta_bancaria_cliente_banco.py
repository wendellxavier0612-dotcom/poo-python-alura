class ContaBancaria:
	contas = []

	def __init__(self, titular, saldo):
		self._titular = titular
		self._saldo = int(saldo)
		self._ativo = False
		ContaBancaria.contas.append(self)

	def __str__(self):
		return f'{self._titular} | {self._saldo}'

	@classmethod
	def listar_contas(cls):
		for conta in cls.contas:
			print(f'{conta._titular} | {conta._saldo} | {conta._ativo}')

	@property
	def ativo(self):
		return self._ativo
	
	def ativar_conta(self):
		self._ativo = True

	@property
	def titular(self):
		return self._titular
	
	

conta1 = ContaBancaria('Maria', 500)
conta2 = ContaBancaria('João', 235)
conta3 = ContaBancaria('Ana', 1024)
conta3.ativar_conta()
conta4 = ContaBancaria('Jorge', 1846)

ContaBancaria.listar_contas()

print(conta4.titular)



class ClienteBanco:

	clientes = []

	def __init__(self, nome, cpf, profissao, telefone, fidelidade):
		self._nome = nome
		self._cpf = cpf
		self._profissao = profissao
		self._telefone = telefone
		self._fidelidade = fidelidade
		ClienteBanco.clientes.append(self)

	@classmethod
	def listar_clientes(cls):
		for cliente in cls.clientes:
			print(f'{cliente._nome} | {cliente._cpf} | {cliente._profissao} | {cliente._telefone} | {cliente._fidelidade}')

cliente1 = ClienteBanco('Maria', '12345678901', 'Professora', '(01) 234567890', 'sim')
cliente2 = ClienteBanco('João', '23456789012', 'Arquiteto', '(12) 345678901', 'sim')
cliente3 = ClienteBanco('Ana', '34567890123', 'Designer', '(23) 456789012', 'não')


print()
print()
print('Lista de clientes: ')
ClienteBanco.listar_clientes()