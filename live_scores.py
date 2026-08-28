
import asyncio
import threading
import time

from models import (
    buscar_jogo,
    atualizar_placar,
    atualizar_status_jogo,
    criar_evento_jogo
)

from notifications import notification_manager


# =========================================================
# JOGOS AO VIVO
# =========================================================

jogos_ao_vivo = {}

lock = threading.Lock()


# =========================================================
# CLASSE DO JOGO
# =========================================================

class LiveGame:

    def __init__(
        self,
        jogo_id,
        time_casa,
        time_fora,
        placar_casa=0,
        placar_fora=0,
        minuto=0
    ):

        self.jogo_id = jogo_id
        self.time_casa = time_casa
        self.time_fora = time_fora

        self.placar_casa = placar_casa
        self.placar_fora = placar_fora

        self.minuto = minuto
        self.status = "ao_vivo"

        self.rodando = False
        self.thread = None

    # =====================================================
    # DADOS DO JOGO
    # =====================================================

    def to_dict(self):

        return {
            "jogo_id": self.jogo_id,
            "time_casa": self.time_casa,
            "time_fora": self.time_fora,
            "placar_casa": self.placar_casa,
            "placar_fora": self.placar_fora,
            "minuto": self.minuto,
            "status": self.status
        }

    # =====================================================
    # INICIAR JOGO
    # =====================================================

    def iniciar(self):

        if self.rodando:
            return False

        self.rodando = True
        self.status = "ao_vivo"

        atualizar_status_jogo(
            self.jogo_id,
            "ao_vivo"
        )

        self.thread = threading.Thread(
            target=self._contador,
            daemon=True
        )

        self.thread.start()

        print(
            f"[LIVE] Jogo iniciado: "
            f"{self.time_casa} x {self.time_fora}"
        )

        return True

    # =====================================================
    # CONTADOR
    # =====================================================

    def _contador(self):

        while self.rodando:

            time.sleep(60)

            if not self.rodando:
                break

            self.minuto += 1

            atualizar_placar(
                self.jogo_id,
                self.placar_casa,
                self.placar_fora,
                self.minuto,
                "ao_vivo"
            )

    # =====================================================
    # REGISTRAR GOL
    # =====================================================

    def gol(self, time_marcou):

        # -----------------------------------------------
        # Verificar time
        # -----------------------------------------------

        if time_marcou == self.time_casa:

            self.placar_casa += 1

        elif time_marcou == self.time_fora:

            self.placar_fora += 1

        else:

            raise ValueError(
                "O time informado não pertence ao jogo."
            )

        # -----------------------------------------------
        # Atualizar banco
        # -----------------------------------------------

        atualizar_placar(
            self.jogo_id,
            self.placar_casa,
            self.placar_fora,
            self.minuto,
            "ao_vivo"
        )

        # -----------------------------------------------
        # Registrar evento
        # -----------------------------------------------

        criar_evento_jogo(
            jogo_id=self.jogo_id,
            tipo="gol",
            time=time_marcou,
            minuto=self.minuto,
            placar_casa=self.placar_casa,
            placar_fora=self.placar_fora,
            descricao=f"Gol do {time_marcou}"
        )

        # -----------------------------------------------
        # Enviar notificação
        # -----------------------------------------------

        enviar_notificacao_gol(
            self
        )

        print(
            f"[LIVE] ⚽ GOL DO {time_marcou.upper()}!"
        )

        print(
            f"[LIVE] Placar: "
            f"{self.placar_casa} x "
            f"{self.placar_fora}"
        )

        return self.to_dict()

    # =====================================================
    # ENCERRAR
    # =====================================================

    def parar(self):

        self.rodando = False
        self.status = "encerrado"

        atualizar_status_jogo(
            self.jogo_id,
            "encerrado"
        )

        atualizar_placar(
            self.jogo_id,
            self.placar_casa,
            self.placar_fora,
            self.minuto,
            "encerrado"
        )

        print(
            f"[LIVE] Jogo encerrado: "
            f"{self.time_casa} x {self.time_fora}"
        )

        return self.to_dict()


# =========================================================
# NOTIFICAÇÃO DE GOL
# =========================================================

def enviar_notificacao_gol(jogo):

    placar = (
        f"{jogo.placar_casa} x "
        f"{jogo.placar_fora}"
    )

    try:

        notification_manager.enviar_gol(
            jogo_id=jogo.jogo_id,
            time=(
                jogo.time_casa
                if jogo.placar_casa > 0
                else jogo.time_fora
            ),
            placar=placar,
            minuto=jogo.minuto
        )

        print(
            "[NOTIFICAÇÃO] Gol enviado "
            "pelo WebSocket."
        )

    except Exception as erro:

        print(
            f"[NOTIFICAÇÃO] Erro ao enviar: "
            f"{erro}"
        )


# =========================================================
# CRIAR JOGO AO VIVO
# =========================================================

def criar_jogo_ao_vivo(jogo_id):

    jogo = buscar_jogo(
        jogo_id
    )

    if jogo is None:

        raise ValueError(
            "Jogo não encontrado."
        )

    with lock:

        if jogo_id in jogos_ao_vivo:

            return jogos_ao_vivo[
                jogo_id
            ]

        live_game = LiveGame(
            jogo_id=jogo["id"],
            time_casa=jogo["time_casa"],
            time_fora=jogo["time_fora"],
            placar_casa=jogo["placar_casa"],
            placar_fora=jogo["placar_fora"],
            minuto=jogo["minuto"]
        )

        jogos_ao_vivo[
            jogo_id
        ] = live_game

    live_game.iniciar()

    return live_game


# =========================================================
# BUSCAR JOGO AO VIVO
# =========================================================

def buscar_jogo_ao_vivo(jogo_id):

    with lock:

        return jogos_ao_vivo.get(
            jogo_id
        )


# =========================================================
# LISTAR JOGOS AO VIVO
# =========================================================

def listar_jogos_ao_vivo():

    with lock:

        return [
            jogo.to_dict()
            for jogo in jogos_ao_vivo.values()
        ]


# =========================================================
# REGISTRAR GOL
# =========================================================

def registrar_gol(
    jogo_id,
    time
):

    jogo = buscar_jogo_ao_vivo(
        jogo_id
    )

    if jogo is None:

        raise ValueError(
            "O jogo não está ao vivo."
        )

    return jogo.gol(
        time
    )


# =========================================================
# ATUALIZAR JOGO
# =========================================================

def atualizar_jogo(
    jogo_id,
    placar_casa,
    placar_fora,
    minuto=None
):

    jogo = buscar_jogo_ao_vivo(
        jogo_id
    )

    if jogo is None:

        raise ValueError(
            "O jogo não está ao vivo."
        )

    jogo.placar_casa = placar_casa
    jogo.placar_fora = placar_fora

    if minuto is not None:

        jogo.minuto = minuto

    atualizar_placar(
        jogo_id,
        placar_casa,
        placar_fora,
        jogo.minuto,
        "ao_vivo"
    )

    return jogo.to_dict()


# =========================================================
# ENCERRAR JOGO
# =========================================================

def encerrar_jogo(jogo_id):

    with lock:

        jogo = jogos_ao_vivo.get(
            jogo_id
        )

        if jogo is None:

            raise ValueError(
                "O jogo não está ao vivo."
            )

        resultado = jogo.parar()

        del jogos_ao_vivo[
            jogo_id
        ]

    return resultado


# =========================================================
# CARREGAR JOGOS DO BANCO
# =========================================================

def carregar_jogos_ao_vivo():

    from database import buscar_todos

    jogos = buscar_todos(
        """
        SELECT *
        FROM jogos
        WHERE status = 'ao_vivo'
        ORDER BY id ASC
        """
    )

    for jogo in jogos:

        try:

            criar_jogo_ao_vivo(
                jogo["id"]
            )

        except Exception as erro:

            print(
                f"[LIVE] Erro ao carregar jogo: "
                f"{erro}"
            )


# =========================================================
# MONITORAMENTO
# =========================================================

async def monitorar_jogos():

    print(
        "[LIVE] Monitoramento iniciado."
    )

    while True:

        try:

            with lock:

                jogos = list(
                    jogos_ao_vivo.values()
                )

            for jogo in jogos:

                if jogo.status != "ao_vivo":
                    continue

                atualizar_placar(
                    jogo.jogo_id,
                    jogo.placar_casa,
                    jogo.placar_fora,
                    jogo.minuto,
                    "ao_vivo"
                )

            await asyncio.sleep(10)

        except Exception as erro:

            print(
                f"[LIVE] Erro: {erro}"
            )

            await asyncio.sleep(5)


# =========================================================
# TESTE
# =========================================================

def testar():

    print("")
    print(
        "=========================================="
    )
    print(
        "       EASYSPORT - LIVE SCORES"
    )
    print(
        "=========================================="
    )
    print("")

    carregar_jogos_ao_vivo()

    jogos = listar_jogos_ao_vivo()

    print(
        f"[LIVE] Jogos carregados: "
        f"{len(jogos)}"
    )

    for jogo in jogos:

        print(
            f"⚽ {jogo['time_casa']} "
            f"{jogo['placar_casa']} x "
            f"{jogo['placar_fora']} "
            f"{jogo['time_fora']}"
        )

    print("")
    print(
        "[LIVE] Sistema funcionando!"
    )


# =========================================================
# EXECUÇÃO
# =========================================================

if __name__ == "__main__":

    testar()