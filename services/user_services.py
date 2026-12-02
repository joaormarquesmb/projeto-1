import bcrypt
from config.db import criar_conexao


def insert_cliente(
    nome: str, cpf: str, telefone: str, email: str, endereco: str
):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = """
                INSERT INTO cliente (nome, cpf, telefone, email, endereco)
                VALUES (%s, %s, %s, %s, %s);
            """
            cursor.execute(sql, (nome, cpf, telefone, email, endereco))
            con.commit()
            print("\nCliente cadastrado com sucesso!")
    except Exception as e:
        print(f"Erro ao cadastrar cliente: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def listar_clientes():
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            cursor.execute("SELECT * FROM cliente;")
            clientes = cursor.fetchall()
            print("\n--- Clientes Cadastrados ---")
            for c in clientes:
                print(c)
    except Exception as e:
        print(f"Erro ao listar clientes: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def listar_produtos():
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = """
                SELECT p.codigo, p.nome, c.descricao, p.preco, p.quantidade_disponivel 
                FROM produto p
                JOIN categoria c ON p.id_categoria = c.id_categoria;
            """
            cursor.execute(sql)
            produtos = cursor.fetchall()
            
            print("\n--- CATÁLOGO DE PRODUTOS (POKÉCARDS) ---")
            for p in produtos:
                print(f"[{p[0]}] {p[1]} | Categoria: {p[2]} | R$ {p[3]:.2f} | Estoque: {p[4]}")
    except Exception as e:
        print(f"Erro ao listar produtos: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def buscar_produto_por_nome(termo):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = """
                SELECT p.codigo, p.nome, c.descricao, p.preco, p.quantidade_disponivel 
                FROM produto p 
                JOIN categoria c ON p.id_categoria = c.id_categoria 
                WHERE p.nome LIKE %s;
            """
            termo_busca = f"%{termo}%"
            cursor.execute(sql, (termo_busca,))
            produtos = cursor.fetchall()
            
            print(f"\n--- Resultados da busca por '{termo}' ---")
            if not produtos:
                print("Nenhum produto encontrado com esse nome.")
            for p in produtos:
                print(f"[{p[0]}] {p[1]} | Categoria: {p[2]} | R$ {p[3]:.2f} | Estoque: {p[4]}")
    except Exception as e:
        print(f"Erro ao buscar produto: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def listar_produtos_ordenados():
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = """
                SELECT p.codigo, p.nome, c.descricao, p.preco, p.quantidade_disponivel 
                FROM produto p 
                JOIN categoria c ON p.id_categoria = c.id_categoria 
                ORDER BY p.preco ASC;
            """
            cursor.execute(sql)
            produtos = cursor.fetchall()
            
            print("\n--- Produtos Ordenados por Preço (Menor para Maior) ---")
            for p in produtos:
                print(f"[{p[0]}] {p[1]} | Categoria: {p[2]} | R$ {p[3]:.2f} | Estoque: {p[4]}")
    except Exception as e:
        print(f"Erro ao listar produtos ordenados: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def atualizar_preco_produto(codigo, novo_preco):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = "UPDATE produto SET preco = %s WHERE codigo = %s;"
            cursor.execute(sql, (novo_preco, codigo))
            con.commit()
            print("\nPreço do produto atualizado com sucesso!")
    except Exception as e:
        print(f"Erro ao atualizar preço: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def deletar_produto(codigo):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = "DELETE FROM produto WHERE codigo = %s;"
            cursor.execute(sql, (codigo,))
            con.commit()
            print("\nProduto deletado com sucesso!")
    except Exception as e:
        print(f"Erro ao deletar produto: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def cadastrar_usuario(email, senha_pura):
    con = None
    cursor = None
    try:
        bytes_senha = senha_pura.encode('utf-8')
        salt = bcrypt.gensalt()
        hash_senha = bcrypt.hashpw(bytes_senha, salt).decode('utf-8')

        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = "INSERT INTO usuario (email, senha) VALUES (%s, %s);"
            cursor.execute(sql, (email, hash_senha))
            con.commit()
            print("\nUsuário cadastrado com sucesso com senha criptografada!")
    except Exception as e:
        print(f"Erro ao cadastrar usuário: {e}")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def fazer_login(email, senha_pura):
    con = None
    cursor = None
    try:
        con = criar_conexao()
        if con:
            cursor = con.cursor()
            sql = "SELECT senha FROM usuario WHERE email = %s;"
            cursor.execute(sql, (email,))
            resultado = cursor.fetchone()

            if resultado:
                hash_salvo = resultado[0]
                if bcrypt.checkpw(senha_pura.encode('utf-8'), hash_salvo.encode('utf-8')):
                    print("\nLogin realizado com sucesso! Bem-vindo(a)!")
                    return True
                else:
                    print("\nSenha incorreta!")
                    return False
            else:
                print("\nE-mail não encontrado!")
                return False
    except Exception as e:
        print(f"Erro ao realizar login: {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()