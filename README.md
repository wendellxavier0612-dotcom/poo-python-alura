# POO Python - Alura

Repositório com meus estudos de **Programação Orientada a Objetos (POO)** em Python, desenvolvidos durante o curso da [Alura](https://www.alura.com.br/). Cada arquivo evolui um pouco além do anterior, mostrando a progressão dos conceitos.

## 📂 Arquivos e conceitos

### `carro_restaurante_cliente.py`
Primeiro contato com classes. Três classes independentes (`Carro`, `Restaurante`, `Cliente`), cada uma mantendo uma **lista de classe** com todas as instâncias criadas.
- Conceitos: `__init__`, atributos de instância, atributo de classe (lista compartilhada), `__str__`.

### `pessoa_property.py`
Introdução ao decorator `@property`, transformando um método em um atributo de leitura (`pessoa.saudacao`, sem parênteses).
- Conceitos: `@property`, método que altera o estado do objeto (`aniversario()`).

### `conta_bancaria_cliente_banco.py`
Salto para encapsulamento: atributos "privados" com `_underscore`, `@classmethod` para operar sobre a lista de instâncias, e uma property somente-leitura (sem setter).
- Conceitos: encapsulamento, `@classmethod` (`cls`), `@property` somente-leitura.

### `livro.py`
Classe `Livro` com `@staticmethod` combinado a list comprehension para filtrar instâncias por critério.
- Conceitos: `@staticmethod`, list comprehension sobre lista de classe.

### `biblioteca_uso.py` e `main.py`
Aplicações práticas da classe `Livro`, simulando um sistema de biblioteca — reaproveitando a mesma classe em contextos diferentes.
- Conceito: reuso de classes via `import`.

### `app.py` + pacote `modelos/`
O arquivo mais avançado do repositório: organiza as classes em um **pacote** (`modelos/`), separando `Restaurante` e `Avaliacao` em módulos distintos. Mostra um restaurante recebendo avaliações de clientes e calculando a média.
- Conceitos: organização em pacotes/módulos, `@classmethod`, `@property` (inclusive uma property que formata a saída, como `ativo` retornando `⌧`/`☐`), composição entre objetos (`Restaurante` guarda uma lista de `Avaliacao`).

**Estrutura:**
```
poo-python-alura/
├── app.py
└── modelos/
    ├── __init__.py
    ├── restaurante.py
    └── avaliacao.py
```

## 🛠️ Tecnologias

- Python 3 (⚠️ `app.py`/`restaurante.py` usam f-strings com aspas aninhadas, recurso exclusivo do **Python 3.12+**)

## ▶️ Como executar

A maioria dos arquivos pode ser executado individualmente:
```
python nome_do_arquivo.py
```

`biblioteca_uso.py` e `main.py` dependem de `livro.py` estar na mesma pasta. `app.py` depende da pasta `modelos/` estar no mesmo diretório.

## 📚 Sobre

Projetos criados durante o curso de Python (POO) da [Alura](https://www.alura.com.br/), evoluindo de classes simples até encapsulamento, decorators (`@property`, `@classmethod`, `@staticmethod`) e reuso de código entre arquivos.
