from modelos.restaurante import Restaurante
from modelos.avaliacao import Avaliacao

restaurante_praca = Restaurante('praça', 'Gourmet')
restaurante_pizza = Restaurante('Pizza Place', 'Italiana')

restaurante_praca.receber_avaliacao('Gui', 5)
restaurante_praca.receber_avaliacao('Lais', 4)
restaurante_praca.receber_avaliacao('Emy', 5)



def main():
	Restaurante.listar_restaurantes()

if __name__ == '__main__':
	main()
