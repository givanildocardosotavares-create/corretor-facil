# Funções auxiliares de leitura e validação de dados digitados.


# Lê um texto e só aceita se não for vazio.

def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Campo obrigatório.")


# Lê um número inteiro (usado em menus).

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


# Confere os 11 dígitos do CPF e os dois dígitos verificadores.

def cpf_valido(cpf):
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    for tamanho in (9, 10):
        soma = sum(int(cpf[i]) * (tamanho + 1 - i) for i in range(tamanho))
        digito = (soma * 10) % 11 % 10
        if digito != int(cpf[tamanho]):
            return False
    return True


# Lê um CPF (com ou sem pontuação) e devolve só os 11 dígitos.

def ler_cpf(mensagem):
    while True:
        valor = input(mensagem).strip()
        cpf = "".join(ch for ch in valor if ch.isdigit())
        if cpf_valido(cpf):
            return cpf
        print("CPF inválido. Digite os 11 dígitos (com ou sem pontuação).")


# Formata 11 dígitos como 000.000.000-00 para exibir na tela.

def formatar_cpf(cpf):
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"


# Lê um e-mail e exige um "@" seguido de domínio com ponto.

def ler_email(mensagem):
    while True:
        valor = input(mensagem).strip()
        if "@" in valor and "." in valor.split("@")[-1]:
            return valor
        print("E-mail inválido. Exemplo: nome@email.com")