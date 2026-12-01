import psycopg2


def criar_conexao():
    try:
        conn = psycopg2.connect(
            dbname='meu_projeto',
            user='postgres',
            password='j1r2m3',
            host='localhost',
            port='5432'
        )
        print("conexão com sucesso!")
        return conn
    except Exception as e:
        print(f"Erro de conexão: {e}")