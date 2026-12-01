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