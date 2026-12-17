# Métodos de Dicionários
dicionario = {
    "nome": "João",
    "idade": 30,
    "altura": 1.75,
    "profissao": "Engenheiro"
}

# copy()
copia = dicionario.copy()
print(copia)

# keys()
print(dicionario.keys())

# values()
print(dicionario.values())

# items()
print(dicionario.items())

# get()
print(dicionario.get("nome"))

# pop()
print(dicionario.pop("idade"))

# popitem()
print(dicionario.popitem())

# update()
dicionario.update({"cidade": "São Paulo"})
print(dicionario)

# clear()
dicionario.clear()
print(dicionario)