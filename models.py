

from database import (
    executar,
    buscar_um,
    buscar_todos,
    atualizar,
    deletar
)


# =========================================================
# USUÁRIOS
# =========================================================

def criar_usuario(
    nome,
    email,
    senha,
    telefone=None,
    data_nascimento=None,
    cidade=None
):

    return executar(
        """
        INSERT INTO usuarios
        (
            nome,
            email,
            senha,
            telefone,
            data_nascimento,
            cidade
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            nome,
            email,
            senha,
            telefone,
            data_nascimento,
            cidade
        )
    )


def buscar_usuario_por_email(email):

    return buscar_um(
        """
        SELECT *
        FROM usuarios
        WHERE email = ?
        """,
        (email,)
    )


def buscar_usuario_por_id(usuario_id):

    return buscar_um(
        """
        SELECT *
        FROM usuarios
        WHERE id = ?
        """,
        (usuario_id,)
    )


def listar_usuarios():

    return buscar_todos(
        """
        SELECT
            id,
            nome,
            email,
            telefone,
            data_nascimento,
            cidade,
            criado_em
        FROM usuarios
        ORDER BY id DESC
        """
    )


def atualizar_usuario(
    usuario_id,
    nome=None,
    email=None,
    telefone=None,
    data_nascimento=None,
    cidade=None
):

    usuario = buscar_usuario_por_id(
        usuario_id
    )

    if usuario is None:
        return False

    valores = {
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "data_nascimento": data_nascimento,
        "cidade": cidade
    }

    campos = []
    parametros = []

    for campo, valor in valores.items():

        if valor is not None:

            campos.append(
                f"{campo} = ?"
            )

            parametros.append(valor)

    if not campos:
        return False

    parametros.append(usuario_id)

    atualizar(
        f"""
        UPDATE usuarios
        SET {", ".join(campos)}
        WHERE id = ?
        """,
        tuple(parametros)
    )

    return True


def deletar_usuario(usuario_id):

    return deletar(
        """
        DELETE FROM usuarios
        WHERE id = ?
        """,
        (usuario_id,)
    )


# =========================================================
# JOGOS
# =========================================================

def criar_jogo(
    time_casa,
    time_fora,
    campeonato=None,
    data_jogo=None,
    hora_jogo=None,
    placar_casa=0,
    placar_fora=0,
    minuto=0,
    status="agendado"
):

    return executar(
        """
        INSERT INTO jogos
        (
            time_casa,
            time_fora,
            campeonato,
            data_jogo,
            hora_jogo,
            placar_casa,
            placar_fora,
            minuto,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            time_casa,
            time_fora,
            campeonato,
            data_jogo,
            hora_jogo,
            placar_casa,
            placar_fora,
            minuto,
            status
        )
    )


def buscar_jogo(jogo_id):

    return buscar_um(
        """
        SELECT *
        FROM jogos
        WHERE id = ?
        """,
        (jogo_id,)
    )


def listar_jogos():

    return buscar_todos(
        """
        SELECT *
        FROM jogos
        ORDER BY data_jogo, hora_jogo
        """
    )


def listar_jogos_ao_vivo():

    return buscar_todos(
        """
        SELECT *
        FROM jogos
        WHERE status = 'ao_vivo'
        ORDER BY data_jogo, hora_jogo
        """
    )


def atualizar_placar(
    jogo_id,
    placar_casa,
    placar_fora,
    minuto=0,
    status="ao_vivo"
):

    return atualizar(
        """
        UPDATE jogos
        SET
            placar_casa = ?,
            placar_fora = ?,
            minuto = ?,
            status = ?,
            atualizado_em = CURRENT_TIMESTAMP
        WHERE id = ?
        """,
        (
            placar_casa,
            placar_fora,
            minuto,
            status,
            jogo_id
        )
    )


def atualizar_status_jogo(
    jogo_id,
    status
):

    return atualizar(
        """
        UPDATE jogos
        SET
            status = ?,
            atualizado_em = CURRENT_TIMESTAMP
        WHERE id = ?
        """,
        (
            status,
            jogo_id
        )
    )


def deletar_jogo(jogo_id):

    return deletar(
        """
        DELETE FROM jogos
        WHERE id = ?
        """,
        (jogo_id,)
    )


# =========================================================
# NOTÍCIAS
# =========================================================

def criar_noticia(
    titulo,
    conteudo,
    imagem=None,
    categoria=None,
    autor=None
):

    return executar(
        """
        INSERT INTO noticias
        (
            titulo,
            conteudo,
            imagem,
            categoria,
            autor
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            titulo,
            conteudo,
            imagem,
            categoria,
            autor
        )
    )


def buscar_noticia(noticia_id):

    return buscar_um(
        """
        SELECT *
        FROM noticias
        WHERE id = ?
        """,
        (noticia_id,)
    )


def listar_noticias():

    return buscar_todos(
        """
        SELECT *
        FROM noticias
        ORDER BY id DESC
        """
    )


def deletar_noticia(noticia_id):

    return deletar(
        """
        DELETE FROM noticias
        WHERE id = ?
        """,
        (noticia_id,)
    )


# =========================================================
# NOTIFICAÇÕES
# =========================================================

def criar_notificacao(
    tipo,
    titulo,
    mensagem,
    jogo_id=None,
    minuto=None,
    usuario_id=None
):

    return executar(
        """
        INSERT INTO notificacoes
        (
            usuario_id,
            tipo,
            titulo,
            mensagem,
            jogo_id,
            minuto
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            usuario_id,
            tipo,
            titulo,
            mensagem,
            jogo_id,
            minuto
        )
    )


def listar_notificacoes_usuario(
    usuario_id
):

    return buscar_todos(
        """
        SELECT *
        FROM notificacoes
        WHERE usuario_id = ?
        ORDER BY id DESC
        """,
        (usuario_id,)
    )


def listar_todas_notificacoes():

    return buscar_todos(
        """
        SELECT *
        FROM notificacoes
        ORDER BY id DESC
        """
    )


def marcar_notificacao_lida(
    notificacao_id
):

    return atualizar(
        """
        UPDATE notificacoes
        SET lida = 1
        WHERE id = ?
        """,
        (notificacao_id,)
    )


def deletar_notificacao(
    notificacao_id
):

    return deletar(
        """
        DELETE FROM notificacoes
        WHERE id = ?
        """,
        (notificacao_id,)
    )


# =========================================================
# EVENTOS DOS JOGOS
# =========================================================

def criar_evento_jogo(
    jogo_id,
    tipo,
    time=None,
    minuto=None,
    placar_casa=None,
    placar_fora=None,
    descricao=None
):

    return executar(
        """
        INSERT INTO eventos_jogo
        (
            jogo_id,
            tipo,
            time,
            minuto,
            placar_casa,
            placar_fora,
            descricao
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            jogo_id,
            tipo,
            time,
            minuto,
            placar_casa,
            placar_fora,
            descricao
        )
    )


def listar_eventos_jogo(
    jogo_id
):

    return buscar_todos(
        """
        SELECT *
        FROM eventos_jogo
        WHERE jogo_id = ?
        ORDER BY minuto ASC, id ASC
        """,
        (jogo_id,)
    )


# =========================================================
# INGRESSOS
# =========================================================

def criar_ingresso(
    usuario_id,
    jogo_id,
    quantidade=1,
    setor=None,
    preco=0,
    status="reservado"
):

    return executar(
        """
        INSERT INTO ingressos
        (
            usuario_id,
            jogo_id,
            quantidade,
            setor,
            preco,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            usuario_id,
            jogo_id,
            quantidade,
            setor,
            preco,
            status
        )
    )


def listar_ingressos_usuario(
    usuario_id
):

    return buscar_todos(
        """
        SELECT
            ingressos.*,
            jogos.time_casa,
            jogos.time_fora,
            jogos.data_jogo,
            jogos.hora_jogo
        FROM ingressos
        INNER JOIN jogos
            ON jogos.id = ingressos.jogo_id
        WHERE ingressos.usuario_id = ?
        ORDER BY ingressos.id DESC
        """,
        (usuario_id,)
    )


def buscar_ingresso(ingresso_id):

    return buscar_um(
        """
        SELECT *
        FROM ingressos
        WHERE id = ?
        """,
        (ingresso_id,)
    )


def atualizar_status_ingresso(
    ingresso_id,
    status
):

    return atualizar(
        """
        UPDATE ingressos
        SET status = ?
        WHERE id = ?
        """,
        (
            status,
            ingresso_id
        )
    )


# =========================================================
# TRANSMISSÕES
# =========================================================

def criar_transmissao(
    jogo_id,
    plataforma,
    canal=None,
    url=None
):

    return executar(
        """
        INSERT INTO transmissoes
        (
            jogo_id,
            plataforma,
            canal,
            url
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            jogo_id,
            plataforma,
            canal,
            url
        )
    )


def listar_transmissoes(
    jogo_id
):

    return buscar_todos(
        """
        SELECT *
        FROM transmissoes
        WHERE jogo_id = ?
        ORDER BY id ASC
        """,
        (jogo_id,)
    )


def deletar_transmissao(
    transmissao_id
):

    return deletar(
        """
        DELETE FROM transmissoes
        WHERE id = ?
        """,
        (transmissao_id,)
    )


# =========================================================
# FAVORITOS
# =========================================================

def adicionar_favorito(
    usuario_id,
    time
):

    try:

        return executar(
            """
            INSERT INTO favoritos
            (
                usuario_id,
                time
            )
            VALUES (?, ?)
            """,
            (
                usuario_id,
                time
            )
        )

    except Exception:

        return False


def listar_favoritos(
    usuario_id
):

    return buscar_todos(
        """
        SELECT *
        FROM favoritos
        WHERE usuario_id = ?
        ORDER BY id DESC
        """,
        (usuario_id,)
    )


def remover_favorito(
    usuario_id,
    time
):

    return deletar(
        """
        DELETE FROM favoritos
        WHERE usuario_id = ?
        AND time = ?
        """,
        (
            usuario_id,
            time
        )
    )


# =========================================================
# PALPITES
# =========================================================

def criar_palpite(
    usuario_id,
    jogo_id,
    placar_casa,
    placar_fora
):

    return executar(
        """
        INSERT INTO palpites
        (
            usuario_id,
            jogo_id,
            placar_casa,
            placar_fora
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            usuario_id,
            jogo_id,
            placar_casa,
            placar_fora
        )
    )


def listar_palpites_usuario(
    usuario_id
):

    return buscar_todos(
        """
        SELECT
            palpites.*,
            jogos.time_casa,
            jogos.time_fora
        FROM palpites
        INNER JOIN jogos
            ON jogos.id = palpites.jogo_id
        WHERE palpites.usuario_id = ?
        ORDER BY palpites.id DESC
        """,
        (usuario_id,)
    )


def listar_palpites_jogo(
    jogo_id
):

    return buscar_todos(
        """
        SELECT *
        FROM palpites
        WHERE jogo_id = ?
        ORDER BY id DESC
        """,
        (jogo_id,)
    )


# =========================================================
# TIMES
# =========================================================

def criar_time(
    nome,
    escudo=None,
    pais=None,
    campeonato=None
):

    return executar(
        """
        INSERT INTO times
        (
            nome,
            escudo,
            pais,
            campeonato
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            nome,
            escudo,
            pais,
            campeonato
        )
    )


def buscar_time(
    time_id
):

    return buscar_um(
        """
        SELECT *
        FROM times
        WHERE id = ?
        """,
        (time_id,)
    )


def listar_times():

    return buscar_todos(
        """
        SELECT *
        FROM times
        ORDER BY nome ASC
        """
    )


def buscar_time_por_nome(
    nome
):

    return buscar_um(
        """
        SELECT *
        FROM times
        WHERE nome = ?
        """,
        (nome,)
    )


def deletar_time(
    time_id
):

    return deletar(
        """
        DELETE FROM times
        WHERE id = ?
        """,
        (time_id,)
    )


# =========================================================
# TESTE DO MODELS
# =========================================================

if __name__ == "__main__":

    print("")
    print(
        "=========================================="
    )
    print(
        "       EASYSPORT - TESTE DOS MODELS"
    )
    print(
        "=========================================="
    )
    print("")

    try:

        from database import criar_tabelas

        criar_tabelas()

        print(
            "[MODELS] Banco conectado."
        )

        print(
            "[MODELS] Testando consulta de usuários..."
        )

        usuarios = listar_usuarios()

        print(
            f"[MODELS] Usuários encontrados: "
            f"{len(usuarios)}"
        )

        print(
            "[MODELS] Testando consulta de jogos..."
        )

        jogos = listar_jogos()

        print(
            f"[MODELS] Jogos encontrados: "
            f"{len(jogos)}"
        )

        print("")
        print(
            "[MODELS] Tudo funcionando!"
        )

    except Exception as erro:

        print("")
        print(
            f"[MODELS] ERRO: {erro}"
        )