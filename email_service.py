
import os
import smtplib

from dotenv import load_dotenv

load_dotenv()

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


# =========================================================
# CONFIGURAÇÕES
# =========================================================

SMTP_HOST = os.getenv(
    "SMTP_HOST",
    "smtp.gmail.com"
)

SMTP_PORT = int(
    os.getenv(
        "SMTP_PORT",
        "587"
    )
)

EMAIL_USUARIO = os.getenv(
    "EMAIL_USUARIO",
    ""
)

EMAIL_SENHA = os.getenv(
    "EMAIL_SENHA",
    ""
)


# =========================================================
# VERIFICAR CONFIGURAÇÃO
# =========================================================

def email_configurado():

    return bool(
        EMAIL_USUARIO
        and EMAIL_SENHA
    )


# =========================================================
# ENVIAR E-MAIL
# =========================================================

def enviar_email(
    destinatario,
    assunto,
    mensagem
):

    if not email_configurado():

        print(
            "[EMAIL] Serviço não configurado."
        )

        return False

    try:

        email = MIMEMultipart()

        email["From"] = EMAIL_USUARIO
        email["To"] = destinatario
        email["Subject"] = assunto

        corpo = MIMEText(
            mensagem,
            "plain",
            "utf-8"
        )

        email.attach(corpo)

        servidor = smtplib.SMTP(
            SMTP_HOST,
            SMTP_PORT
        )

        servidor.starttls()

        servidor.login(
            EMAIL_USUARIO,
            EMAIL_SENHA
        )

        servidor.sendmail(
            EMAIL_USUARIO,
            destinatario,
            email.as_string()
        )

        servidor.quit()

        print(
            f"[EMAIL] Enviado para "
            f"{destinatario}"
        )

        return True

    except Exception as erro:

        print(
            f"[EMAIL] Erro ao enviar: "
            f"{erro}"
        )

        return False


# =========================================================
# EMAIL DE BOAS-VINDAS
# =========================================================

def enviar_email_boas_vindas(
    nome,
    destinatario
):

    assunto = (
        "Bem-vindo ao EasySport!"
    )

    mensagem = f"""
Olá, {nome}!

Seja bem-vindo ao EasySport.

Agora você poderá acompanhar:

- Jogos ao vivo
- Placar em tempo real
- Notícias esportivas
- Notificações de gols
- Jogos passados
- Próximos jogos
- Onde assistir
- Ingressos
- Favoritos
- Palpites

Obrigado por utilizar o EasySport!

Equipe EasySport
"""

    return enviar_email(
        destinatario,
        assunto,
        mensagem
    )


# =========================================================
# EMAIL DE NOTIFICAÇÃO DE GOL
# =========================================================

def enviar_email_gol(
    destinatario,
    time,
    placar,
    minuto
):

    assunto = (
        f"⚽ Gol no EasySport!"
    )

    mensagem = f"""
⚽ GOL!

O {time} marcou!

Placar:
{placar}

Minuto:
{minuto}'

Acompanhe o jogo em tempo real pelo EasySport.

Equipe EasySport
"""

    return enviar_email(
        destinatario,
        assunto,
        mensagem
    )


# =========================================================
# EMAIL DE CONFIRMAÇÃO DE INGRESSO
# =========================================================

def enviar_email_ingresso(
    destinatario,
    nome,
    time_casa,
    time_fora,
    quantidade,
    setor
):

    assunto = (
        "Confirmação de ingresso - EasySport"
    )

    mensagem = f"""
Olá, {nome}!

Seu ingresso foi registrado com sucesso.

Jogo:
{time_casa} x {time_fora}

Quantidade:
{quantidade}

Setor:
{setor or "Não informado"}

Obrigado por utilizar o EasySport!

Equipe EasySport
"""

    return enviar_email(
        destinatario,
        assunto,
        mensagem
    )


# =========================================================
# EMAIL DE RECUPERAÇÃO DE CONTA
# =========================================================

def enviar_email_recuperacao(
    destinatario,
    nome,
    codigo
):

    assunto = (
        "Recuperação de conta - EasySport"
    )

    mensagem = f"""
Olá, {nome}!

Foi solicitada uma recuperação
de conta no EasySport.

Seu código de recuperação é:

{codigo}

Se você não solicitou essa recuperação,
ignore esta mensagem.

Equipe EasySport
"""

    return enviar_email(
        destinatario,
        assunto,
        mensagem
    )


# =========================================================
# TESTE
# =========================================================

def testar():

    print("")
    print(
        "=========================================="
    )
    print(
        "        EASYSPORT - EMAIL SERVICE"
    )
    print(
        "=========================================="
    )
    print("")

    if email_configurado():

        print(
            "[EMAIL] Configuração encontrada."
        )

        print(
            f"[EMAIL] Servidor: "
            f"{SMTP_HOST}:{SMTP_PORT}"
        )

        print(
            f"[EMAIL] Conta: "
            f"{EMAIL_USUARIO}"
        )

    else:

        print(
            "[EMAIL] Serviço ainda não configurado."
        )

        print(
            "[EMAIL] Configure o arquivo .env."
        )

    print("")


# =========================================================
# EXECUÇÃO
# =========================================================

if __name__ == "__main__":

    testar()