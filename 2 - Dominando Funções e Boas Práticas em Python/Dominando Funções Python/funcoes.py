# Funções simples

# Função simples sem parâmetros: apenas exibe uma mensagem fixa na tela
def exibir_mensagem():
	print("Olá Mundo")

# Função com parâmetro obrigatório: recebe um nome e exibe uma saudação personalizada
def exibir_mensagem_2(nome):
	print(f"Seja bem vindo {nome}!")

# Função com parâmetro opcional (valor padrão "Arthur"): se nenhum nome for informado, usa "Arthur"
def exibir_mensagem_3 (nome = "Arthur"):
	print(f"Seja bem vindo {nome}!")

# Chamada da função sem argumentos
exibir_mensagem()

# Chamada passando o argumento de forma nomeada (keyword argument)
exibir_mensagem_2(nome ="Guilherme")

# Chamada passando o argumento de forma posicional
exibir_mensagem_2("Guilherme")

# Chamada sem argumentos: utiliza o valor padrão ("Arthur")
exibir_mensagem_3()

# Chamada sobrescrevendo o valor padrão com "Chappie"
exibir_mensagem_3(nome ="Chappie")


# Função com retorno: recebe uma lista (ou iterável) de números e retorna a soma total usando sum()
def calcular_total(numeros):
        return sum (numeros)


# Função com múltiplos retornos: calcula o antecessor e o sucessor de um número e retorna ambos em uma tupla
def retornar_antecessor_e_sucessor(numero):
    antecessor = numero -1
    sucessor = numero + 1
    return antecessor,sucessor

# Exibe o retorno da função calcular_total passando uma lista de números (resultado: 64)
print(calcular_total([10,20, 34])) #64

# Exibe a tupla retornada com o antecessor e o sucessor de 10 (resultado: (9, 11))
print(retornar_antecessor_e_sucessor(10)) #(9,11)

# Função sem retorno explícito: retorna None por padrão.
# O Python interpreta funções que não têm um return statement explícito como se tivessem return None no final.
def funcao_3():
    print("imprimindo")
    return None

resultado = funcao_3() #None
print(resultado) #None


# Funções com Argumentos Nomeados

# Função que recebe 4 parâmetros obrigatórios e exibe os dados do carro salvo
def salvar_carro(marca, modelo, ano, placa):
    print(f"Salvando carro: {marca} {modelo} {ano} {placa}")

# Chamada com argumentos posicionais: a ordem dos valores deve seguir exatamente a dos parâmetros
salvar_carro("Toyota", "Corolla", 2022, "ABC-1234")

# Chamada com argumentos nomeados (chave=valor): deixa explícito qual valor vai para cada parâmetro
salvar_carro(marca="Toyota", modelo="Corolla", ano=2022, placa="ABC-1234")

# Chamada com argumentos nomeados fora de ordem: a ordem não importa quando os nomes são informados
salvar_carro(placa="ABC-1234", ano=2022, marca="Toyota", modelo="Corolla")

# Chamada usando desempacotamento de dicionário (**): converte cada par chave/valor em um argumento nomeado
salvar_carro(**{"marca":"Toyota", "modelo":"Corolla", "ano":2022, "placa":"ABC-1234"})


# *Args e **Kwargs

# Função usando *args (tupla de argumentos posicionais variáveis) e **kwargs (dicionário de argumentos nomeados variáveis)
def exibir_poema (data_extenso, *args, **kwargs):
    # Junta todos os argumentos posicionais extras (versos) em uma única string, um por linha
    texto = "\n".join(args)
    # Percorre os pares chave/valor de kwargs, capitaliza a chave com .title() e junta tudo com quebras de linha
    meta_dados = "\n".join([f"{chave.title()}: {valor}" for chave,valor in kwargs.items()])
    # Monta a mensagem final combinando cabeçalho, versos e metadados separados por linhas em branco
    mensagem = f"{data_extenso}\n\n{texto}\n\n{meta_dados}"
    print(mensagem)

# Chamada da função:
# - "Zen of Python" vai para data_extenso
# - Os versos seguintes vão para *args como uma tupla
# - autor e ano vão para **kwargs como um dicionário {"autor": "Van Rossum", "ano": 1991}
exibir_poema(
    "Quarta-feira, 17 de Dezembro de 2026", 
    "Zen of Python", "Beautiful is better than ugly.", 
    "Explicit is better than implicit.", 
    autor= "Van Rossum", 
    ano = 1991 
    )

def criar_carro ( modelo, ano, placa, /, marca, motor, combustivel):
    print(modelo, ano, placa, marca, mortor, combustivel)

# Positional-Only Parameters (/)
# O / força com que os parâmetros seguintes (modelo, ano, placa) sejam passados apenas na ordem posicional.
# Isso significa que não é permitido usar argumentos nomeados para esses parâmetros.
# Por exemplo: criar_carro(modelo="Fusion", 2020, "ABC-1234") resultaria em um erro de sintaxe.

# Keyword-Only Parameters (**kw_only)
# Os parâmetros que vem depois do **kw_only (marca, mortor, combustivel) são obrigados a serem passados como argumentos nomeados.
# Isso garante que o código que chama a função deixe explícito o que cada valor representa.

# Exemplo de chamada válida:
criar_carro("Fusion", 2020, "ABC-1234", marca="Ford", motor="V6", combustivel="Gasolina")

def criar_carro2(*, modelo, ano, placa, motor, combustivel):
    print(modelo, ano, placa, motor, combustivel)

# Exemplo de chamada válida:
criar_carro2(modelo="Fusion", ano=2020, placa="ABC-1234", motor="V6", combustivel="Gasolina")

def criar_carro3(modelo, ano, placa, /, *, marca, motor, combustivel):
    print(modelo, ano, placa, marca, motor, combustivel)

# Exemplo de chamada válida:
criar_carro3("Fusion", 2020, "ABC-1234", marca="Ford", motor="V6", combustivel="Gasolina")