# =========================================================
# EASYSPORT - DATABASE.PY
# Banco de dados SQLite
#
# Sem SQLAlchemy
# Sem bibliotecas externas
# =========================================================

import sqlite3
import os


# =========================================================
# CONFIGURAÇÃO
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DATABASE_FILE = os.path.join(
    BASE_DIR,
    "easysport.db"
)


# =========================================================
# CONEXÃO
# =========================================================

def conectar():

    conexao = sqlite3.connect(
        DATABASE_FILE,
        timeout=10
    )

    conexao.row_factory = sqlite3.Row

    # Permite trabalhar melhor com chaves estrangeiras
    conexao.execute(
        "PRAGMA foreign_keys = ON"
    )

    return conexao


# =========================================================
# CRIAR TABELA
# =========================================================

def criar_tabelas():

    conexao = conectar()

    cursor = conexao.cursor()

    try:

        # =================================================
        # USUÁRIOS
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                nome TEXT NOT NULL,

                email TEXT NOT NULL UNIQUE,

                senha TEXT NOT NULL,

                telefone TEXT,

                data_nascimento TEXT,

                cidade TEXT,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # =================================================
        # JOGOS
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS jogos (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                time_casa TEXT NOT NULL,

                time_fora TEXT NOT NULL,

                campeonato TEXT,

                data_jogo TEXT,

                hora_jogo TEXT,

                placar_casa INTEGER DEFAULT 0,

                placar_fora INTEGER DEFAULT 0,

                minuto INTEGER DEFAULT 0,

                status TEXT DEFAULT 'agendado',

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP,

                atualizado_em TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # =================================================
        # NOTÍCIAS
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS noticias (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                titulo TEXT NOT NULL,

                conteudo TEXT NOT NULL,

                imagem TEXT,

                categoria TEXT,

                autor TEXT,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # =================================================
        # NOTIFICAÇÕES
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notificacoes (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                usuario_id INTEGER,

                tipo TEXT NOT NULL,

                titulo TEXT NOT NULL,

                mensagem TEXT NOT NULL,

                jogo_id INTEGER,

                minuto INTEGER,

                lida INTEGER DEFAULT 0,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (
                    usuario_id
                )
                REFERENCES usuarios(id)
                ON DELETE CASCADE,

                FOREIGN KEY (
                    jogo_id
                )
                REFERENCES jogos(id)
                ON DELETE CASCADE
            )
        """)

        # =================================================
        # INGRESSOS
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ingressos (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                usuario_id INTEGER NOT NULL,

                jogo_id INTEGER NOT NULL,

                quantidade INTEGER DEFAULT 1,

                setor TEXT,

                preco REAL DEFAULT 0,

                status TEXT DEFAULT 'reservado',

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (
                    usuario_id
                )
                REFERENCES usuarios(id)
                ON DELETE CASCADE,

                FOREIGN KEY (
                    jogo_id
                )
                REFERENCES jogos(id)
                ON DELETE CASCADE
            )
        """)

        # =================================================
        # TRANSMISSÕES
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transmissoes (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                jogo_id INTEGER NOT NULL,

                plataforma TEXT NOT NULL,

                canal TEXT,

                url TEXT,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (
                    jogo_id
                )
                REFERENCES jogos(id)
                ON DELETE CASCADE
            )
        """)

        # =================================================
        # FAVORITOS
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS favoritos (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                usuario_id INTEGER NOT NULL,

                time TEXT NOT NULL,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP,

                UNIQUE (
                    usuario_id,
                    time
                ),

                FOREIGN KEY (
                    usuario_id
                )
                REFERENCES usuarios(id)
                ON DELETE CASCADE
            )
        """)

        # =================================================
        # APOSTAS / PALPITES
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS palpites (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                usuario_id INTEGER,

                jogo_id INTEGER NOT NULL,

                placar_casa INTEGER NOT NULL,

                placar_fora INTEGER NOT NULL,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (
                    usuario_id
                )
                REFERENCES usuarios(id)
                ON DELETE CASCADE,

                FOREIGN KEY (
                    jogo_id
                )
                REFERENCES jogos(id)
                ON DELETE CASCADE
            )
        """)

        # =================================================
        # TABELA DE TIMES
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS times (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                nome TEXT NOT NULL UNIQUE,

                escudo TEXT,

                pais TEXT,

                campeonato TEXT,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # =================================================
        # NOTIFICAÇÕES DE GOL
        # =================================================

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS eventos_jogo (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                jogo_id INTEGER NOT NULL,

                tipo TEXT NOT NULL,

                time TEXT,

                minuto INTEGER,

                placar_casa INTEGER,

                placar_fora INTEGER,

                descricao TEXT,

                criado_em TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (
                    jogo_id
                )
                REFERENCES jogos(id)
                ON DELETE CASCADE
            )
        """)

        # =================================================
        # ÍNDICES
        # =================================================

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_jogos_status
            ON jogos(status)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_notificacoes_usuario
            ON notificacoes(usuario_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_notificacoes_jogo
            ON notificacoes(jogo_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_eventos_jogo
            ON eventos_jogo(jogo_id)
        """)

        # =================================================
        # SALVAR
        # =================================================

        conexao.commit()

        print(
            "[BANCO] Tabelas criadas/verificadas com sucesso!"
        )

        print(
            f"[BANCO] Arquivo: {DATABASE_FILE}"
        )

    except sqlite3.Error as erro:

        conexao.rollback()

        print(
            f"[BANCO] Erro ao criar tabelas: {erro}"
        )

        raise

    finally:

        conexao.close()


# =========================================================
# TESTAR CONEXÃO
# =========================================================

def testar_conexao():

    conexao = None

    try:

        conexao = conectar()

        conexao.execute(
            "SELECT 1"
        )

        return True

    except sqlite3.Error as erro:

        print(
            f"[BANCO] Erro na conexão: {erro}"
        )

        return False

    finally:

        if conexao:

            conexao.close()


# =========================================================
# EXECUTAR CONSULTA
# =========================================================

def executar(
    sql,
    parametros=()
):

    conexao = conectar()

    try:

        cursor = conexao.cursor()

        cursor.execute(
            sql,
            parametros
        )

        conexao.commit()

        return cursor.lastrowid

    except sqlite3.Error as erro:

        conexao.rollback()

        print(
            f"[BANCO] Erro SQL: {erro}"
        )

        raise

    finally:

        conexao.close()


# =========================================================
# BUSCAR UM REGISTRO
# =========================================================

def buscar_um(
    sql,
    parametros=()
):

    conexao = conectar()

    try:

        cursor = conexao.cursor()

        cursor.execute(
            sql,
            parametros
        )

        resultado = cursor.fetchone()

        return resultado

    finally:

        conexao.close()


# =========================================================
# BUSCAR VÁRIOS REGISTROS
# =========================================================

def buscar_todos(
    sql,
    parametros=()
):

    conexao = conectar()

    try:

        cursor = conexao.cursor()

        cursor.execute(
            sql,
            parametros
        )

        resultados = cursor.fetchall()

        return resultados

    finally:

        conexao.close()


# =========================================================
# ATUALIZAR REGISTRO
# =========================================================

def atualizar(
    sql,
    parametros=()
):

    conexao = conectar()

    try:

        cursor = conexao.cursor()

        cursor.execute(
            sql,
            parametros
        )

        conexao.commit()

        return cursor.rowcount

    except sqlite3.Error as erro:

        conexao.rollback()

        print(
            f"[BANCO] Erro ao atualizar: {erro}"
        )

        raise

    finally:

        conexao.close()


# =========================================================
# DELETAR REGISTRO
# =========================================================

def deletar(
    sql,
    parametros=()
):

    conexao = conectar()

    try:

        cursor = conexao.cursor()

        cursor.execute(
            sql,
            parametros
        )

        conexao.commit()

        return cursor.rowcount

    except sqlite3.Error as erro:

        conexao.rollback()

        print(
            f"[BANCO] Erro ao deletar: {erro}"
        )

        raise

    finally:

        conexao.close()


# =========================================================
# INFORMAÇÕES DO BANCO
# =========================================================

def informacoes_banco():

    conexao = conectar()

    try:

        cursor = conexao.cursor()

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            ORDER BY name
        """)

        tabelas = cursor.fetchall()

        return [
            tabela["name"]
            for tabela in tabelas
        ]

    finally:

        conexao.close()


# =========================================================
# TESTE DIRETO
# =========================================================

if __name__ == "__main__":

    print("")
    print(
        "=========================================="
    )
    print(
        "       EASYSPORT - TESTE DO BANCO"
    )
    print(
        "=========================================="
    )
    print("")

    criar_tabelas()

    if testar_conexao():

        print(
            "[BANCO] Conexão funcionando!"
        )

        print("")

        print(
            "[BANCO] Tabelas existentes:"
        )

        for tabela in informacoes_banco():

            print(
                f"  ✓ {tabela}"
            )

    else:

        print(
            "[BANCO] Falha na conexão!"
        )

    print("")