

class UsuarioSchema:

    def __init__(
        self,
        nome,
        email,
        senha,
        telefone=None,
        data_nascimento=None,
        cidade=None
    ):

        self.nome = nome
        self.email = email
        self.senha = senha
        self.telefone = telefone
        self.data_nascimento = data_nascimento
        self.cidade = cidade

    def validar(self):

        erros = []

        if not self.nome:
            erros.append(
                "O nome é obrigatório."
            )

        if not self.email:
            erros.append(
                "O email é obrigatório."
            )

        if "@" not in self.email:
            erros.append(
                "Email inválido."
            )

        if not self.senha:
            erros.append(
                "A senha é obrigatória."
            )

        if len(self.senha) < 4:
            erros.append(
                "A senha deve ter pelo menos 4 caracteres."
            )

        return erros

    def to_dict(self):

        return {
            "nome": self.nome,
            "email": self.email,
            "senha": self.senha,
            "telefone": self.telefone,
            "data_nascimento": self.data_nascimento,
            "cidade": self.cidade
        }


# =========================================================
# LOGIN
# =========================================================

class LoginSchema:

    def __init__(
        self,
        email,
        senha
    ):

        self.email = email
        self.senha = senha

    def validar(self):

        erros = []

        if not self.email:
            erros.append(
                "O email é obrigatório."
            )

        if not self.senha:
            erros.append(
                "A senha é obrigatória."
            )

        return erros


# =========================================================
# JOGO
# =========================================================

class JogoSchema:

    def __init__(
        self,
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

        self.time_casa = time_casa
        self.time_fora = time_fora
        self.campeonato = campeonato
        self.data_jogo = data_jogo
        self.hora_jogo = hora_jogo
        self.placar_casa = placar_casa
        self.placar_fora = placar_fora
        self.minuto = minuto
        self.status = status

    def validar(self):

        erros = []

        if not self.time_casa:
            erros.append(
                "O time da casa é obrigatório."
            )

        if not self.time_fora:
            erros.append(
                "O time visitante é obrigatório."
            )

        if self.time_casa == self.time_fora:
            erros.append(
                "Os times precisam ser diferentes."
            )

        if self.placar_casa < 0:
            erros.append(
                "O placar da casa não pode ser negativo."
            )

        if self.placar_fora < 0:
            erros.append(
                "O placar visitante não pode ser negativo."
            )

        if self.minuto < 0:
            erros.append(
                "O minuto não pode ser negativo."
            )

        status_validos = [
            "agendado",
            "ao_vivo",
            "encerrado",
            "cancelado"
        ]

        if self.status not in status_validos:
            erros.append(
                "Status do jogo inválido."
            )

        return erros

    def to_dict(self):

        return {
            "time_casa": self.time_casa,
            "time_fora": self.time_fora,
            "campeonato": self.campeonato,
            "data_jogo": self.data_jogo,
            "hora_jogo": self.hora_jogo,
            "placar_casa": self.placar_casa,
            "placar_fora": self.placar_fora,
            "minuto": self.minuto,
            "status": self.status
        }


# =========================================================
# GOL
# =========================================================

class GolSchema:

    def __init__(
        self,
        jogo_id,
        time,
        minuto,
        placar_casa,
        placar_fora
    ):

        self.jogo_id = jogo_id
        self.time = time
        self.minuto = minuto
        self.placar_casa = placar_casa
        self.placar_fora = placar_fora

    def validar(self):

        erros = []

        if not self.jogo_id:
            erros.append(
                "O jogo é obrigatório."
            )

        if not self.time:
            erros.append(
                "O time que marcou o gol é obrigatório."
            )

        if self.minuto < 0:
            erros.append(
                "O minuto não pode ser negativo."
            )

        if self.placar_casa < 0:
            erros.append(
                "Placar inválido."
            )

        if self.placar_fora < 0:
            erros.append(
                "Placar inválido."
            )

        return erros

    def to_dict(self):

        return {
            "jogo_id": self.jogo_id,
            "time": self.time,
            "minuto": self.minuto,
            "placar_casa": self.placar_casa,
            "placar_fora": self.placar_fora
        }


# =========================================================
# NOTIFICAÇÃO
# =========================================================

class NotificacaoSchema:

    def __init__(
        self,
        tipo,
        titulo,
        mensagem,
        jogo_id=None,
        minuto=None,
        usuario_id=None
    ):

        self.tipo = tipo
        self.titulo = titulo
        self.mensagem = mensagem
        self.jogo_id = jogo_id
        self.minuto = minuto
        self.usuario_id = usuario_id

    def validar(self):

        erros = []

        if not self.tipo:
            erros.append(
                "O tipo da notificação é obrigatório."
            )

        if not self.titulo:
            erros.append(
                "O título é obrigatório."
            )

        if not self.mensagem:
            erros.append(
                "A mensagem é obrigatória."
            )

        return erros

    def to_dict(self):

        return {
            "tipo": self.tipo,
            "titulo": self.titulo,
            "mensagem": self.mensagem,
            "jogo_id": self.jogo_id,
            "minuto": self.minuto,
            "usuario_id": self.usuario_id
        }


# =========================================================
# NOTÍCIA
# =========================================================

class NoticiaSchema:

    def __init__(
        self,
        titulo,
        conteudo,
        imagem=None,
        categoria=None,
        autor=None
    ):

        self.titulo = titulo
        self.conteudo = conteudo
        self.imagem = imagem
        self.categoria = categoria
        self.autor = autor

    def validar(self):

        erros = []

        if not self.titulo:
            erros.append(
                "O título é obrigatório."
            )

        if not self.conteudo:
            erros.append(
                "O conteúdo é obrigatório."
            )

        return erros

    def to_dict(self):

        return {
            "titulo": self.titulo,
            "conteudo": self.conteudo,
            "imagem": self.imagem,
            "categoria": self.categoria,
            "autor": self.autor
        }


# =========================================================
# INGRESSO
# =========================================================

class IngressoSchema:

    def __init__(
        self,
        usuario_id,
        jogo_id,
        quantidade=1,
        setor=None,
        preco=0
    ):

        self.usuario_id = usuario_id
        self.jogo_id = jogo_id
        self.quantidade = quantidade
        self.setor = setor
        self.preco = preco

    def validar(self):

        erros = []

        if not self.usuario_id:
            erros.append(
                "Usuário é obrigatório."
            )

        if not self.jogo_id:
            erros.append(
                "Jogo é obrigatório."
            )

        if self.quantidade < 1:
            erros.append(
                "A quantidade deve ser maior que zero."
            )

        if self.preco < 0:
            erros.append(
                "O preço não pode ser negativo."
            )

        return erros

    def to_dict(self):

        return {
            "usuario_id": self.usuario_id,
            "jogo_id": self.jogo_id,
            "quantidade": self.quantidade,
            "setor": self.setor,
            "preco": self.preco
        }


# =========================================================
# TRANSMISSÃO
# =========================================================

class TransmissaoSchema:

    def __init__(
        self,
        jogo_id,
        plataforma,
        canal=None,
        url=None
    ):

        self.jogo_id = jogo_id
        self.plataforma = plataforma
        self.canal = canal
        self.url = url

    def validar(self):

        erros = []

        if not self.jogo_id:
            erros.append(
                "O jogo é obrigatório."
            )

        if not self.plataforma:
            erros.append(
                "A plataforma é obrigatória."
            )

        return erros

    def to_dict(self):

        return {
            "jogo_id": self.jogo_id,
            "plataforma": self.plataforma,
            "canal": self.canal,
            "url": self.url
        }


# =========================================================
# PALPITE
# =========================================================

class PalpiteSchema:

    def __init__(
        self,
        usuario_id,
        jogo_id,
        placar_casa,
        placar_fora
    ):

        self.usuario_id = usuario_id
        self.jogo_id = jogo_id
        self.placar_casa = placar_casa
        self.placar_fora = placar_fora

    def validar(self):

        erros = []

        if not self.usuario_id:
            erros.append(
                "Usuário é obrigatório."
            )

        if not self.jogo_id:
            erros.append(
                "Jogo é obrigatório."
            )

        if self.placar_casa < 0:
            erros.append(
                "Placar inválido."
            )

        if self.placar_fora < 0:
            erros.append(
                "Placar inválido."
            )

        return erros

    def to_dict(self):

        return {
            "usuario_id": self.usuario_id,
            "jogo_id": self.jogo_id,
            "placar_casa": self.placar_casa,
            "placar_fora": self.placar_fora
        }


# =========================================================
# TESTE
# =========================================================

if __name__ == "__main__":

    print("")
    print("==========================================")
    print("       EASYSPORT - TESTE SCHEMAS")
    print("==========================================")
    print("")

    usuario = UsuarioSchema(
        nome="Usuário Teste",
        email="teste@email.com",
        senha="1234"
    )

    erros = usuario.validar()

    if erros:

        print("[SCHEMAS] Erros encontrados:")

        for erro in erros:
            print(f"  - {erro}")

    else:

        print(
            "[SCHEMAS] Usuário válido!"
        )

    print("")
    print("[SCHEMAS] Tudo funcionando!")