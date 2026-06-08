


import os
import psycopg
from dotenv import load_dotenv


load_dotenv()


def conectar():
    conexao = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode=os.getenv("DB_SSLMODE")
    )

    return conexao


def cadastrar_cliente(nome):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO clientes (nome)
        VALUES (%s);
    """, (nome,))

    conexao.commit()
    cursor.close()
    conexao.close()

    print("Cliente cadastrado com sucesso.")


def buscar_clientes(nome=None):
    conexao = conectar()
    cursor = conexao.cursor()

    if nome is None or nome == "":
        cursor.execute("""
            SELECT id, nome
            FROM clientes
            ORDER BY id;
        """)
    else:
        cursor.execute("""
            SELECT id, nome
            FROM clientes
            WHERE nome ILIKE %s
            ORDER BY id;
        """, (f"%{nome}%",))

    clientes = cursor.fetchall()

    cursor.close()
    conexao.close()

    return clientes


def cadastrar_produto(nome, valor_sugerido):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO produtos (nome, valor_sugerido)
        VALUES (%s, %s);
    """, (nome, valor_sugerido))

    conexao.commit()
    cursor.close()
    conexao.close()

    print("Produto cadastrado com sucesso.")


def buscar_produtos(nome=None):
    conexao = conectar()
    cursor = conexao.cursor()

    if nome is None or nome == "":
        cursor.execute("""
            SELECT id, nome, valor_sugerido
            FROM produtos
            ORDER BY id;
        """)
    else:
        cursor.execute("""
            SELECT id, nome, valor_sugerido
            FROM produtos
            WHERE nome ILIKE %s
            ORDER BY id;
        """, (f"%{nome}%",))

    produtos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return produtos


def processo_cadastrar_cliente():
    nome = input("Digite o nome do cliente: ")

    cadastrar_cliente(nome)


def processo_listar_clientes():
    nome = input("Digite parte do nome do cliente ou pressione ENTER para listar todos: ")

    clientes = buscar_clientes(nome)

    print("\n--- Clientes cadastrados ---")

    if len(clientes) == 0:
        print("Nenhum cliente encontrado.")
        return

    for cliente in clientes:
        print(f"{cliente[0]} - {cliente[1]}")


def processo_cadastrar_produto():
    nome = input("Digite o nome do produto: ")
    valor_sugerido = float(input("Digite o valor sugerido: "))

    cadastrar_produto(nome, valor_sugerido)


def processo_listar_produtos():
    nome = input("Digite parte do nome do produto ou pressione ENTER para listar todos: ")

    produtos = buscar_produtos(nome)

    print("\n--- Produtos cadastrados ---")

    if len(produtos) == 0:
        print("Nenhum produto encontrado.")
        return

    for produto in produtos:
        print(f"{produto[0]} - {produto[1]} - R$ {produto[2]}")


def menu():
    while True:
        print("\n=== Sistema da Lanchonete ===")
        print("1 - Cadastrar cliente")
        print("2 - Listar ou buscar clientes")
        print("3 - Cadastrar produto")
        print("4 - Listar ou buscar produtos")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            processo_cadastrar_cliente()

        elif opcao == "2":
            processo_listar_clientes()

        elif opcao == "3":
            processo_cadastrar_produto()

        elif opcao == "4":
            processo_listar_produtos()

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida.")


menu()

