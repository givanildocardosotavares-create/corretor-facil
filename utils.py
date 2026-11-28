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

# Lê um telefone com DDD e devolve só os dígitos (10 ou 11 dígitos).

def ler_telefone(mensagem):
    while True:
        valor = input(mensagem).strip()
        digitos = "".join(ch for ch in valor if ch.isdigit())
        if len(digitos) in (10, 11):
            return digitos
        print("Telefone inválido. Digite DDD + número (10 ou 11 dígitos).")