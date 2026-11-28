# Funções auxiliares de leitura e validação de dados digitados.


# Lê um texto e só aceita se não for vazio.

def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Campo obrigatório.")


# Lê um número inteiro (usado em menus e IDs).

def ler_inteiro(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor.isdigit():
            return int(valor)
        print("Digite um número inteiro válido.")


# Lê um valor decimal maior que zero (ex.: preço do imóvel).

def ler_valor(mensagem):
    while True:
        valor = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(valor)
            if numero > 0:
                return numero
            print("O valor deve ser maior que zero.")
        except ValueError:
            print("Digite um número válido.")


# Pergunta s/n e devolve True somente se a resposta for "s".

def confirmar(mensagem):
    return input(mensagem + " (s/n): ").strip().lower() == "s"