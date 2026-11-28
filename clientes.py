# Módulo de clientes: CRUD. O telefone é o identificador (ID) do cliente.

from utils import ler_texto, ler_inteiro, ler_telefone, confirmar

# Lista em memória que guarda os clientes.

clientes = []
TIPOS = ["comprador", "locatário", "proprietário"]


# Procura um cliente pelo ID (telefone); devolve None se não existir.

def buscar_cliente_por_id(id_cliente):
    for c in clientes:
        if c["id"] == id_cliente:
            return c
    return None


# Mostra os tipos de cliente e devolve o escolhido.

def escolher_tipo():
    print("1 - Comprador | 2 - Locatário | 3 - Proprietário")
    while True:
        op = ler_inteiro("Tipo: ")
        if 1 <= op <= 3:
            return TIPOS[op - 1]
        print("Opção inválida.")


# Imprime os dados de um cliente em uma linha (nome primeiro).

def mostrar_cliente(c):
    print(f"{c['nome']} | Telefone (ID): {c['id']} | {c['email']} | {c['tipo']}")


# Cadastra um cliente, recusando telefone (ID) repetido.

def cadastrar_cliente():
    print("\n--- Cadastrar cliente ---")
    nome = ler_texto("Nome: ")
    telefone = ler_telefone("Telefone (será o ID): ")
    if buscar_cliente_por_id(telefone) is not None:
        print("Já existe cliente com esse telefone.")
        return
    email = ler_texto("E-mail: ")
    tipo = escolher_tipo()
    clientes.append({"id": telefone, "nome": nome, "email": email, "tipo": tipo})
    print("Cliente cadastrado.")


# Lista todos os clientes cadastrados.

def listar_clientes():
    print("\n--- Lista de clientes ---")
    if not clientes:
        print("Nenhum cliente cadastrado.")
        return
    for c in clientes:
        mostrar_cliente(c)


# Consulta um cliente pelo telefone (ID).

def consultar_cliente():
    c = buscar_cliente_por_id(ler_telefone("Telefone do cliente (ID): "))
    if c is None:
        print("Cliente não encontrado.")
    else:
        mostrar_cliente(c)


# Altera nome, e-mail e tipo; Enter mantém o valor atual. O ID não muda.

def alterar_cliente():
    c = buscar_cliente_por_id(ler_telefone("Telefone do cliente (ID): "))
    if c is None:
        print("Cliente não encontrado.")
        return
    print("Enter mantém o valor atual.")
    c["nome"] = input(f"Nome [{c['nome']}]: ").strip() or c["nome"]
    c["email"] = input(f"E-mail [{c['email']}]: ").strip() or c["email"]
    if confirmar("Alterar o tipo?"):
        c["tipo"] = escolher_tipo()
    print("Cliente alterado.")


# Exclui um cliente, exceto se ele possuir imóveis.

def excluir_cliente():
    c = buscar_cliente_por_id(ler_telefone("Telefone do cliente (ID): "))
    if c is None:
        print("Cliente não encontrado.")
        return
    # import feito aqui dentro para evitar import circular com imoveis.py
    from imoveis import cliente_tem_imoveis
    if cliente_tem_imoveis(c["id"]):
        print("Não é possível excluir: o cliente possui imóveis.")
        return
    if confirmar(f"Excluir {c['nome']}?"):
        clientes.remove(c)
        print("Cliente excluído.")


# Menu do módulo de clientes.

def menu_clientes():
    while True:
        print("\n=== CLIENTES ===")
        print("1 - Cadastrar\n2 - Listar\n3 - Consultar")
        print("4 - Alterar\n5 - Excluir\n0 - Voltar")
        op = ler_inteiro("Opção: ")
        if op == 1: cadastrar_cliente()
        elif op == 2: listar_clientes()
        elif op == 3: consultar_cliente()
        elif op == 4: alterar_cliente()
        elif op == 5: excluir_cliente()
        elif op == 0: break
        else: print("Opção inválida.")