
import asyncio
import json

from websockets.asyncio.server import serve, broadcast


# =========================================================
# GERENCIADOR DE NOTIFICAÇÕES
# =========================================================

class NotificationManager:

    def __init__(self):

        # Usuários conectados
        self.conexoes = set()

        # Loop do servidor WebSocket
        self.loop = None

        # Servidor
        self.servidor = None

        self.ativo = False

        print(
            "[NOTIFICAÇÕES] Sistema criado."
        )

    # =====================================================
    # CONFIGURAR LOOP
    # =====================================================

    def configurar_loop(self, loop):

        self.loop = loop

        print(
            "[NOTIFICAÇÕES] "
            "Loop do WebSocket configurado."
        )

    # =====================================================
    # CONFIGURAR SERVIDOR
    # =====================================================

    def configurar_servidor(
        self,
        servidor
    ):

        self.servidor = servidor

        self.ativo = True

        print(
            "[NOTIFICAÇÕES] "
            "Servidor WebSocket configurado."
        )

    # =====================================================
    # ADICIONAR USUÁRIO
    # =====================================================

    def adicionar(
        self,
        websocket
    ):

        self.conexoes.add(
            websocket
        )

        print(
            "[NOTIFICAÇÕES] "
            f"Usuário conectado. "
            f"Total: {len(self.conexoes)}"
        )

    # =====================================================
    # REMOVER USUÁRIO
    # =====================================================

    def remover(
        self,
        websocket
    ):

        self.conexoes.discard(
            websocket
        )

        print(
            "[NOTIFICAÇÕES] "
            f"Usuário desconectado. "
            f"Total: {len(self.conexoes)}"
        )

    # =====================================================
    # BROADCAST INTERNO
    # =====================================================

    def _broadcast(
        self,
        mensagem
    ):

        if not self.conexoes:

            print(
                "[NOTIFICAÇÕES] "
                "Nenhum usuário conectado."
            )

            return

        try:

            broadcast(
                self.conexoes,
                mensagem
            )

            print(
                "[NOTIFICAÇÕES] "
                f"Mensagem enviada para "
                f"{len(self.conexoes)} usuário(s)."
            )

        except Exception as erro:

            print(
                "[NOTIFICAÇÕES] "
                f"Erro no broadcast: {erro}"
            )

    # =====================================================
    # ENVIAR PARA TODOS
    # =====================================================

    def enviar_para_todos(
        self,
        dados
    ):

        mensagem = json.dumps(
            dados,
            ensure_ascii=False
        )

        # -------------------------------------------------
        # Se o loop não estiver configurado
        # -------------------------------------------------

        if self.loop is None:

            print(
                "[NOTIFICAÇÕES] "
                "Loop WebSocket ainda não iniciado."
            )

            return False

        # -------------------------------------------------
        # Agenda o envio dentro do loop correto
        # -------------------------------------------------

        try:

            self.loop.call_soon_threadsafe(
                self._broadcast,
                mensagem
            )

            return True

        except Exception as erro:

            print(
                "[NOTIFICAÇÕES] "
                f"Erro ao agendar envio: {erro}"
            )

            return False

    # =====================================================
    # ENVIAR GOL
    # =====================================================

    def enviar_gol(
        self,
        jogo_id,
        time,
        placar,
        minuto
    ):

        evento = {

            "tipo": "gol",

            "jogo_id": str(
                jogo_id
            ),

            "time": time,

            "placar": placar,

            "minuto": minuto,

            "titulo": "⚽ GOL!",

            "mensagem":
                f"⚽ GOL DO {time.upper()}!"
        }

        enviado = (
            self.enviar_para_todos(
                evento
            )
        )

        print("")
        print(
            "======================================"
        )
        print(
            "⚽ NOTIFICAÇÃO DE GOL"
        )
        print(
            f"Time: {time}"
        )
        print(
            f"Placar: {placar}"
        )
        print(
            f"Minuto: {minuto}'"
        )
        print(
            "======================================"
        )
        print("")

        return enviado

    # =====================================================
    # NOTIFICAÇÃO NORMAL
    # =====================================================

    def enviar_notificacao(
        self,
        titulo,
        mensagem,
        tipo="geral",
        jogo_id=None
    ):

        dados = {

            "tipo": tipo,

            "titulo": titulo,

            "mensagem": mensagem,

            "jogo_id": jogo_id
        }

        return self.enviar_para_todos(
            dados
        )

    # =====================================================
    # PARAR
    # =====================================================

    def parar(self):

        self.ativo = False

        self.conexoes.clear()

        print(
            "[NOTIFICAÇÕES] "
            "Sistema encerrado."
        )


# =========================================================
# INSTÂNCIA GLOBAL
# =========================================================

notification_manager = (
    NotificationManager()
)


# =========================================================
# HANDLER DO WEBSOCKET
# =========================================================

async def websocket_handler(
    websocket
):

    notification_manager.adicionar(
        websocket
    )

    try:

        # -------------------------------------------------
        # MENSAGEM DE CONEXÃO
        # -------------------------------------------------

        mensagem = {

            "tipo": "conexao",

            "status": "conectado",

            "mensagem":
                "🔔 Notificações do EasySport ativadas!"
        }

        await websocket.send(
            json.dumps(
                mensagem,
                ensure_ascii=False
            )
        )

        # -------------------------------------------------
        # AGUARDAR MENSAGENS
        # -------------------------------------------------

        async for mensagem_recebida in websocket:

            try:

                dados = json.loads(
                    mensagem_recebida
                )

                tipo = dados.get(
                    "tipo"
                )

                # -----------------------------------------
                # PING
                # -----------------------------------------

                if tipo == "ping":

                    await websocket.send(
                        json.dumps(
                            {
                                "tipo": "pong"
                            },
                            ensure_ascii=False
                        )
                    )

                # -----------------------------------------
                # IDENTIFICAÇÃO
                # -----------------------------------------

                elif tipo == "identificacao":

                    usuario_id = (
                        dados.get(
                            "usuario_id"
                        )
                    )

                    print(
                        "[NOTIFICAÇÕES] "
                        f"Usuário identificado: "
                        f"{usuario_id}"
                    )

                    resposta = {

                        "tipo":
                            "identificacao",

                        "status":
                            "ok",

                        "usuario_id":
                            usuario_id
                    }

                    await websocket.send(
                        json.dumps(
                            resposta,
                            ensure_ascii=False
                        )
                    )

            except json.JSONDecodeError:

                print(
                    "[NOTIFICAÇÕES] "
                    "Mensagem inválida recebida."
                )

    except Exception as erro:

        print(
            "[NOTIFICAÇÕES] "
            f"Erro na conexão: {erro}"
        )

    finally:

        notification_manager.remover(
            websocket
        )


# =========================================================
# INICIAR SERVIDOR WEBSOCKET
# =========================================================

async def iniciar_servidor_websocket(
    host="0.0.0.0",
    porta=8765
):

    # Pega o loop atual
    loop = asyncio.get_running_loop()

    # Guarda o loop no gerenciador
    notification_manager.configurar_loop(
        loop
    )

    print("")
    print(
        "======================================"
    )
    print(
        "       EASYSPORT - WEBSOCKET"
    )
    print(
        "======================================"
    )

    print(
        f"WebSocket: ws://localhost:{porta}"
    )

    print("")

    # -----------------------------------------------------
    # CRIAR SERVIDOR
    # -----------------------------------------------------

    servidor = await serve(

        websocket_handler,

        host,

        porta
    )

    notification_manager.configurar_servidor(
        servidor
    )

    print(
        "[WEBSOCKET] Servidor iniciado!"
    )

    print(
        "[WEBSOCKET] "
        "Aguardando usuários..."
    )

    print("")

    try:

        # Mantém o servidor funcionando
        await asyncio.Future()

    finally:

        notification_manager.parar()

        servidor.close()

        await servidor.wait_closed()


# =========================================================
# TESTE
# =========================================================

async def teste():

    await iniciar_servidor_websocket()


# =========================================================
# EXECUTAR DIRETAMENTE
# =========================================================

if __name__ == "__main__":

    try:

        asyncio.run(
            teste()
        )

    except KeyboardInterrupt:

        notification_manager.parar()

        print("")
        print(
            "Servidor WebSocket encerrado."
        )