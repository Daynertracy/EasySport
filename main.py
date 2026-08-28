# =========================================================
# EASYSPORT - MAIN.PY
# Servidor principal
#
# Sem FastAPI
# Sem SQLAlchemy
# Sem Pydantic
# =========================================================

import asyncio
import json
import threading
from http.server import (
    HTTPServer,
    BaseHTTPRequestHandler
)

from database import criar_tabelas

from models import (
    criar_usuario,
    buscar_usuario_por_email,
    listar_usuarios,
    criar_jogo,
    buscar_jogo,
    listar_jogos,
    listar_jogos_ao_vivo,
    atualizar_placar,
    atualizar_status_jogo,
    criar_noticia,
    listar_noticias,
    criar_notificacao,
    listar_notificacoes_usuario,
    marcar_notificacao_lida,
    criar_evento_jogo,
    listar_eventos_jogo,
    criar_ingresso,
    listar_ingressos_usuario,
    criar_transmissao,
    listar_transmissoes,
    adicionar_favorito,
    listar_favoritos,
    remover_favorito,
    criar_palpite,
    listar_palpites_usuario,
    listar_palpites_jogo
)

from schemas import (
    UsuarioSchema,
    LoginSchema,
    JogoSchema,
    GolSchema,
    NotificacaoSchema,
    NoticiaSchema,
    IngressoSchema,
    TransmissaoSchema,
    PalpiteSchema
)

from notifications import (
    notification_manager,
    iniciar_servidor_websocket
)


# =========================================================
# CONFIGURAÇÕES
# =========================================================

HTTP_HOST = "0.0.0.0"
HTTP_PORT = 8000

WEBSOCKET_HOST = "0.0.0.0"
WEBSOCKET_PORT = 8765


# =========================================================
# CONVERTER SQLITE ROW PARA DICT
# =========================================================

def converter_dados(dados):

    if dados is None:
        return None

    if isinstance(dados, list):
        return [
            dict(item)
            for item in dados
        ]

    return dict(dados)


# =========================================================
# RESPOSTA HTTP
# =========================================================

class EasySportHandler(
    BaseHTTPRequestHandler
):

    def enviar_json(
        self,
        dados,
        status=200
    ):

        resposta = json.dumps(
            dados,
            ensure_ascii=False
        ).encode("utf-8")

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(resposta))
        )

        self.send_header(
            "Access-Control-Allow-Origin",
            "*"
        )

        self.end_headers()

        self.wfile.write(
            resposta
        )

    # =====================================================
    # GET
    # =====================================================

    def do_GET(self):

        caminho = self.path.split("?")[0]

        # -------------------------------------------------
        # STATUS
        # -------------------------------------------------

        if caminho == "/":

            self.enviar_json({
                "sistema": "EasySport",
                "status": "online",
                "websocket":
                    f"ws://localhost:{WEBSOCKET_PORT}"
            })

            return

        # -------------------------------------------------
        # USUÁRIOS
        # -------------------------------------------------

        if caminho == "/usuarios":

            usuarios = listar_usuarios()

            self.enviar_json(
                converter_dados(usuarios)
            )

            return

        # -------------------------------------------------
        # JOGOS
        # -------------------------------------------------

        if caminho == "/jogos":

            jogos = listar_jogos()

            self.enviar_json(
                converter_dados(jogos)
            )

            return

        # -------------------------------------------------
        # JOGOS AO VIVO
        # -------------------------------------------------

        if caminho == "/jogos/ao-vivo":

            jogos = listar_jogos_ao_vivo()

            self.enviar_json(
                converter_dados(jogos)
            )

            return

        # -------------------------------------------------
        # NOTÍCIAS
        # -------------------------------------------------

        if caminho == "/noticias":

            noticias = listar_noticias()

            self.enviar_json(
                converter_dados(noticias)
            )

            return

        # -------------------------------------------------
        # 404
        # -------------------------------------------------

        self.enviar_json(
            {
                "erro": "Rota não encontrada."
            },
            404
        )

    # =====================================================
    # POST
    # =====================================================

    def do_POST(self):

        caminho = self.path

        try:

            tamanho = int(
                self.headers.get(
                    "Content-Length",
                    0
                )
            )

            corpo = self.rfile.read(
                tamanho
            )

            dados = json.loads(
                corpo.decode("utf-8")
            )

        except Exception:

            self.enviar_json(
                {
                    "erro":
                        "JSON inválido."
                },
                400
            )

            return

        # -------------------------------------------------
        # CADASTRO
        # -------------------------------------------------

        if caminho == "/cadastro":

            schema = UsuarioSchema(
                **dados
            )

            erros = schema.validar()

            if erros:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erros": erros
                    },
                    400
                )

                return

            try:

                usuario_id = criar_usuario(
                    **schema.to_dict()
                )

                self.enviar_json({
                    "sucesso": True,
                    "mensagem":
                        "Usuário cadastrado!",
                    "usuario_id":
                        usuario_id
                })

            except Exception as erro:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erro":
                            "Email já cadastrado ou "
                            "dados inválidos."
                    },
                    400
                )

            return

        # -------------------------------------------------
        # LOGIN
        # -------------------------------------------------

        if caminho == "/login":

            schema = LoginSchema(
                **dados
            )

            erros = schema.validar()

            if erros:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erros": erros
                    },
                    400
                )

                return

            usuario = (
                buscar_usuario_por_email(
                    schema.email
                )
            )

            if usuario is None:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erro":
                            "Usuário não encontrado."
                    },
                    401
                )

                return

            if usuario["senha"] != schema.senha:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erro":
                            "Senha incorreta."
                    },
                    401
                )

                return

            self.enviar_json({
                "sucesso": True,
                "mensagem":
                    "Login realizado!",
                "usuario":
                    converter_dados(usuario)
            })

            return

        # -------------------------------------------------
        # CRIAR JOGO
        # -------------------------------------------------

        if caminho == "/jogos":

            schema = JogoSchema(
                **dados
            )

            erros = schema.validar()

            if erros:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erros": erros
                    },
                    400
                )

                return

            jogo_id = criar_jogo(
                **schema.to_dict()
            )

            self.enviar_json({
                "sucesso": True,
                "jogo_id": jogo_id
            })

            return

        # -------------------------------------------------
        # REGISTRAR GOL
        # -------------------------------------------------

        if caminho == "/jogos/gol":

            try:

                schema = GolSchema(
                    **dados
                )

                erros = schema.validar()

                if erros:

                    self.enviar_json(
                        {
                            "sucesso": False,
                            "erros": erros
                        },
                        400
                    )

                    return

                jogo = buscar_jogo(
                    schema.jogo_id
                )

                if jogo is None:

                    self.enviar_json(
                        {
                            "sucesso": False,
                            "erro":
                                "Jogo não encontrado."
                        },
                        404
                    )

                    return

                # -----------------------------------------
                # REGISTRAR EVENTO
                # -----------------------------------------

                criar_evento_jogo(
                    jogo_id=schema.jogo_id,
                    tipo="gol",
                    time=schema.time,
                    minuto=schema.minuto,
                    placar_casa=schema.placar_casa,
                    placar_fora=schema.placar_fora,
                    descricao=
                        f"Gol do {schema.time}"
                )

                # -----------------------------------------
                # ATUALIZAR PLACAR
                # -----------------------------------------

                atualizar_placar(
                    jogo_id=schema.jogo_id,
                    placar_casa=schema.placar_casa,
                    placar_fora=schema.placar_fora,
                    minuto=schema.minuto,
                    status="ao_vivo"
                )

                # -----------------------------------------
                # SALVAR NOTIFICAÇÃO
                # -----------------------------------------

                titulo = "⚽ GOL!"

                mensagem = (
                    f"⚽ GOL DO "
                    f"{schema.time.upper()}!"
                )

                criar_notificacao(
                    tipo="gol",
                    titulo=titulo,
                    mensagem=mensagem,
                    jogo_id=schema.jogo_id,
                    minuto=schema.minuto
                )

                # -----------------------------------------
                # ENVIAR WEBSOCKET
                # -----------------------------------------

                placar = (
                    f"{schema.placar_casa} x "
                    f"{schema.placar_fora}"
                )

                notification_manager.enviar_gol(
                    jogo_id=schema.jogo_id,
                    time=schema.time,
                    placar=placar,
                    minuto=schema.minuto
                )

                self.enviar_json({
                    "sucesso": True,
                    "mensagem":
                        "Gol registrado!",
                    "jogo_id":
                        schema.jogo_id,
                    "placar":
                        placar
                })

            except Exception as erro:

                print(
                    f"[GOL] Erro: {erro}"
                )

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erro":
                            str(erro)
                    },
                    500
                )

            return

        # -------------------------------------------------
        # STATUS DO JOGO
        # -------------------------------------------------

        if caminho == "/jogos/status":

            jogo_id = dados.get(
                "jogo_id"
            )

            status = dados.get(
                "status"
            )

            if not jogo_id or not status:

                self.enviar_json(
                    {
                        "erro":
                            "jogo_id e status são obrigatórios."
                    },
                    400
                )

                return

            atualizar_status_jogo(
                jogo_id,
                status
            )

            self.enviar_json({
                "sucesso": True,
                "mensagem":
                    "Status atualizado."
            })

            return

        # -------------------------------------------------
        # NOTÍCIA
        # -------------------------------------------------

        if caminho == "/noticias":

            schema = NoticiaSchema(
                **dados
            )

            erros = schema.validar()

            if erros:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erros": erros
                    },
                    400
                )

                return

            noticia_id = criar_noticia(
                **schema.to_dict()
            )

            self.enviar_json({
                "sucesso": True,
                "noticia_id":
                    noticia_id
            })

            return

        # -------------------------------------------------
        # INGRESSO
        # -------------------------------------------------

        if caminho == "/ingressos":

            schema = IngressoSchema(
                **dados
            )

            erros = schema.validar()

            if erros:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erros": erros
                    },
                    400
                )

                return

            ingresso_id = criar_ingresso(
                **schema.to_dict()
            )

            self.enviar_json({
                "sucesso": True,
                "ingresso_id":
                    ingresso_id
            })

            return

        # -------------------------------------------------
        # TRANSMISSÃO
        # -------------------------------------------------

        if caminho == "/transmissoes":

            schema = TransmissaoSchema(
                **dados
            )

            erros = schema.validar()

            if erros:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erros": erros
                    },
                    400
                )

                return

            transmissao_id = criar_transmissao(
                **schema.to_dict()
            )

            self.enviar_json({
                "sucesso": True,
                "transmissao_id":
                    transmissao_id
            })

            return

        # -------------------------------------------------
        # FAVORITO
        # -------------------------------------------------

        if caminho == "/favoritos":

            usuario_id = dados.get(
                "usuario_id"
            )

            time = dados.get(
                "time"
            )

            if not usuario_id or not time:

                self.enviar_json(
                    {
                        "erro":
                            "usuario_id e time são obrigatórios."
                    },
                    400
                )

                return

            resultado = adicionar_favorito(
                usuario_id,
                time
            )

            self.enviar_json({
                "sucesso":
                    bool(resultado)
            })

            return

        # -------------------------------------------------
        # REMOVER FAVORITO
        # -------------------------------------------------

        if caminho == "/favoritos/remover":

            usuario_id = dados.get(
                "usuario_id"
            )

            time = dados.get(
                "time"
            )

            resultado = remover_favorito(
                usuario_id,
                time
            )

            self.enviar_json({
                "sucesso":
                    resultado > 0
            })

            return

        # -------------------------------------------------
        # PALPITE
        # -------------------------------------------------

        if caminho == "/palpites":

            schema = PalpiteSchema(
                **dados
            )

            erros = schema.validar()

            if erros:

                self.enviar_json(
                    {
                        "sucesso": False,
                        "erros": erros
                    },
                    400
                )

                return

            palpite_id = criar_palpite(
                **schema.to_dict()
            )

            self.enviar_json({
                "sucesso": True,
                "palpite_id":
                    palpite_id
            })

            return

        # -------------------------------------------------
        # 404
        # -------------------------------------------------

        self.enviar_json(
            {
                "erro":
                    "Rota POST não encontrada."
            },
            404
        )

    # =====================================================
    # OPTIONS - CORS
    # =====================================================

    def do_OPTIONS(self):

        self.send_response(200)

        self.send_header(
            "Access-Control-Allow-Origin",
            "*"
        )

        self.send_header(
            "Access-Control-Allow-Methods",
            "GET, POST, OPTIONS"
        )

        self.send_header(
            "Access-Control-Allow-Headers",
            "Content-Type"
        )

        self.end_headers()

    # =====================================================
    # EVITAR LOGS DESNECESSÁRIOS
    # =====================================================

    def log_message(
        self,
        formato,
        *args
    ):

        print(
            "[HTTP]",
            formato % args
        )


# =========================================================
# INICIAR SERVIDOR HTTP
# =========================================================

def iniciar_servidor_http():

    servidor = HTTPServer(
        (
            HTTP_HOST,
            HTTP_PORT
        ),
        EasySportHandler
    )

    print(
        f"[HTTP] Servidor iniciado em "
        f"http://localhost:{HTTP_PORT}"
    )

    servidor.serve_forever()


# =========================================================
# INICIAR SERVIDORES
# =========================================================

async def iniciar():

    print("")
    print(
        "=========================================="
    )
    print(
        "          EASYSPORT BACKEND"
    )
    print(
        "=========================================="
    )
    print("")

    # -----------------------------------------------------
    # BANCO
    # -----------------------------------------------------

    print(
        "[BANCO] Criando/verificando tabelas..."
    )

    criar_tabelas()

    print(
        "[BANCO] Banco pronto!"
    )

    print("")

    # -----------------------------------------------------
    # SERVIDOR HTTP
    # -----------------------------------------------------

    thread_http = threading.Thread(
        target=iniciar_servidor_http,
        daemon=True
    )

    thread_http.start()

    # -----------------------------------------------------
    # WEBSOCKET
    # -----------------------------------------------------

    await iniciar_servidor_websocket(
        host=WEBSOCKET_HOST,
        porta=WEBSOCKET_PORT
    )


# =========================================================
# EXECUÇÃO
# =========================================================

if __name__ == "__main__":

    try:

        asyncio.run(
            iniciar()
        )

    except KeyboardInterrupt:

        print("")
        print(
            "[EASYSPORT] "
            "Servidor encerrado."
        )