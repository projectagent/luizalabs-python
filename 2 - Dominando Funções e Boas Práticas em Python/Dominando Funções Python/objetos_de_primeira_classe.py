# Função simples que recebe dois números (a e b) e retorna a soma deles
def somar (a, b):
    return a + b

# Vimos que funções são objetos de primeira classe. O que significa isso na prática?
# Isso significa que podemos tratar funções como qualquer outra variável.

# Função que recebe dois valores (a, b) e outra função como parâmetro (funcao)
def exibir_resultado (a, b, funcao):
    # Executa a função recebida por parâmetro passando a e b
    resultado = funcao(a, b)
    # Exibe o resultado da operação formatado
    print(f"O resultado da operação {a} + {b} é: {resultado}")

# Passa a própria função 'somar' (sem parênteses) como argumento, não o seu resultado
exibir_resultado(10, 20, somar)
