# Dicionario é um conjunto não ordenado de pares de chave e valor
# Cada chave deve ser única e imutável
# O valor pode ser de qualquer tipo

# Dicionario vazio
# Vazio
print(type({}))

# Dicionario com elementos
pessoa = {
    "nome": "João",
    "idade": 30,
    "altura": 1.75,
    "profissao": "Engenheiro"
}

# Também pode ser declarado com dict()
pessoa2 = dict(nome="João", idade=30, altura=1.75, profissao="Engenheiro")
print(pessoa2["altura"])

# Acessando valores
print(pessoa["nome"])
print(pessoa.get("profissao"))

# Adicionando elementos
pessoa["cidade"] = "São Paulo"

# Alterando elementos
pessoa["idade"] = 31

# Removendo elementos
del pessoa["altura"]
pessoa.pop("profissao")

# Iterando sobre o dicionario
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")

# Dicionarios aninhados
pessoa = {
    "nome": "João",
    "idade": 30,
    "altura": 1.75,
    "profissao": "Engenheiro",
    "endereco": {
        "rua": "Rua Principal",
        "numero": 123,
        "bairro": "Centro"
    }
}
# Acessando dicionario aninhado
print(pessoa["endereco"]["rua"])