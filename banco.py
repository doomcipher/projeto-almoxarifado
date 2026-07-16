import sqlite3
from pathlib import Path


PASTA_PROJETO = Path(__file__).resolve().parent
CAMINHO_BANCO = PASTA_PROJETO / "almoxarifado.db"


def conectar():
    """
    Abre e retorna uma conexão com o banco SQLite.
    """

    conexao = sqlite3.connect(CAMINHO_BANCO)

    # Permite acessar as colunas pelo nome.
    conexao.row_factory = sqlite3.Row

    return conexao


def criar_tabela():
    """
    Cria a tabela dados caso ela ainda não exista.
    """

    comando_sql = """
    CREATE TABLE IF NOT EXISTS dados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT NOT NULL UNIQUE,
        nome TEXT NOT NULL,
        descricao TEXT,
        categoria TEXT,
        quantidade INTEGER NOT NULL DEFAULT 0,
        localizacao TEXT,
        estado TEXT,
        ativo INTEGER NOT NULL DEFAULT 1
    );
    """

    with conectar() as conexao:
        conexao.execute(comando_sql)
        conexao.commit()


def cadastrar_produto(
    codigo,
    nome,
    descricao,
    categoria,
    quantidade,
    localizacao,
    estado,
    ativo,
):
    """
    Insere um produto na tabela dados.
    """

    comando_sql = """
    INSERT INTO dados (
        codigo,
        nome,
        descricao,
        categoria,
        quantidade,
        localizacao,
        estado,
        ativo
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?);
    """

    with conectar() as conexao:
        cursor = conexao.execute(
            comando_sql,
            (
                codigo.strip(),
                nome.strip(),
                descricao.strip(),
                categoria.strip(),
                int(quantidade),
                localizacao.strip(),
                estado.strip(),
                int(bool(ativo)),
            ),
        )

        conexao.commit()

        return cursor.lastrowid


def pesquisar_produtos(termo="", filtro="Todos os campos"):
    """
    Pesquisa produtos de acordo com o filtro selecionado.
    Quando o termo estiver vazio, retorna todos os produtos.
    """

    termo = termo.strip()
    valor_pesquisa = f"%{termo}%"

    filtros = {
        "Nome": "nome",
        "Código": "codigo",
        "Categoria": "categoria",
        "Localização": "localizacao",
    }

    if filtro in filtros:
        coluna = filtros[filtro]

        comando_sql = f"""
        SELECT *
        FROM dados
        WHERE {coluna} LIKE ?
        ORDER BY nome;
        """

        parametros = (valor_pesquisa,)

    else:
        comando_sql = """
        SELECT *
        FROM dados
        WHERE codigo LIKE ?
           OR nome LIKE ?
           OR descricao LIKE ?
           OR categoria LIKE ?
           OR localizacao LIKE ?
           OR estado LIKE ?
        ORDER BY nome;
        """

        parametros = (
            valor_pesquisa,
            valor_pesquisa,
            valor_pesquisa,
            valor_pesquisa,
            valor_pesquisa,
            valor_pesquisa,
        )

    with conectar() as conexao:
        cursor = conexao.execute(comando_sql, parametros)
        return cursor.fetchall()


def listar_todos():
    """
    Retorna todos os produtos cadastrados.
    """

    with conectar() as conexao:
        cursor = conexao.execute(
            """
            SELECT *
            FROM dados
            ORDER BY nome;
            """
        )

        return cursor.fetchall()


if __name__ == "__main__":
    criar_tabela()

    print("Banco de dados criado com sucesso!")
    print(f"Local: {CAMINHO_BANCO}")
