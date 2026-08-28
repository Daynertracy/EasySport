
/* =========================================================
   EASYSPORT - SCRIPT.JS
   VERSÃO CORRIGIDA
========================================================= */


/* =========================================================
   VARIÁVEIS
========================================================= */

let slideAtual = 0;
let intervaloCarrossel = null;


/* =========================================================
   ABRIR ABA
========================================================= */

function abrirAba(nomeAba) {

    const abas = document.querySelectorAll(".aba");

    abas.forEach(function (aba) {
        aba.classList.remove("ativa");
    });

    const abaSelecionada =
        document.getElementById(nomeAba);

    if (abaSelecionada) {

        abaSelecionada.classList.add("ativa");

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    } else {

        console.warn(
            "Aba não encontrada:",
            nomeAba
        );

    }

    const menuLinks =
        document.getElementById("menuLinks");

    if (menuLinks) {
        menuLinks.classList.remove("aberto");
    }
}


/* =========================================================
   MENU MOBILE
========================================================= */

function abrirMenu() {

    const menu =
        document.getElementById("menuLinks");

    if (!menu) {
        console.warn("Menu não encontrado.");
        return;
    }

    menu.classList.toggle("aberto");
}


document.addEventListener("click", function (event) {

    const menu =
        document.getElementById("menuLinks");

    const botaoMenu =
        document.querySelector(".menu-mobile");

    if (!menu || !botaoMenu) {
        return;
    }

    if (
        menu.classList.contains("aberto") &&
        !menu.contains(event.target) &&
        !botaoMenu.contains(event.target)
    ) {

        menu.classList.remove("aberto");

    }

});


/* =========================================================
   CARROSSEL
========================================================= */

function mostrarSlide(numero) {

    const slides =
        document.querySelectorAll(".slide");

    const indicadores =
        document.querySelectorAll(".indicador");

    if (slides.length === 0) {
        return;
    }

    if (numero >= slides.length) {
        slideAtual = 0;
    }

    if (numero < 0) {
        slideAtual = slides.length - 1;
    }

    slides.forEach(function (slide) {
        slide.classList.remove("ativo");
    });

    indicadores.forEach(function (indicador) {
        indicador.classList.remove("ativo");
    });

    if (slides[slideAtual]) {
        slides[slideAtual].classList.add("ativo");
    }

    if (indicadores[slideAtual]) {
        indicadores[slideAtual].classList.add("ativo");
    }
}


/* =========================================================
   PRÓXIMO SLIDE
========================================================= */

function proximoSlide() {

    const slides =
        document.querySelectorAll(".slide");

    if (slides.length === 0) {
        return;
    }

    slideAtual++;

    if (slideAtual >= slides.length) {
        slideAtual = 0;
    }

    mostrarSlide(slideAtual);

    reiniciarCarrossel();
}


/* =========================================================
   SLIDE ANTERIOR
========================================================= */

function slideAnterior() {

    const slides =
        document.querySelectorAll(".slide");

    if (slides.length === 0) {
        return;
    }

    slideAtual--;

    if (slideAtual < 0) {
        slideAtual = slides.length - 1;
    }

    mostrarSlide(slideAtual);

    reiniciarCarrossel();
}


/* =========================================================
   INICIAR CARROSSEL
========================================================= */

function iniciarCarrossel() {

    const slides =
        document.querySelectorAll(".slide");

    if (slides.length === 0) {
        return;
    }

    slideAtual = 0;

    mostrarSlide(slideAtual);

    reiniciarCarrossel();
}


/* =========================================================
   REINICIAR CARROSSEL
========================================================= */

function reiniciarCarrossel() {

    const slides =
        document.querySelectorAll(".slide");

    if (slides.length === 0) {
        return;
    }

    if (intervaloCarrossel !== null) {
        clearInterval(intervaloCarrossel);
    }

    intervaloCarrossel =
        setInterval(function () {

            slideAtual++;

            if (slideAtual >= slides.length) {
                slideAtual = 0;
            }

            mostrarSlide(slideAtual);

        }, 5000);
}


/* =========================================================
   CADASTRO
========================================================= */

function enviarCadastro(event) {

    if (event) {
        event.preventDefault();
    }

    const nome =
        document.getElementById("nome");

    const cpf =
        document.getElementById("cpf");

    const dataNascimento =
        document.getElementById("dataNascimento");

    const telefone =
        document.getElementById("telefone");

    const email =
        document.getElementById("email");

    const senha =
        document.getElementById("senha");

    const confirmarSenha =
        document.getElementById("confirmarSenha");

    const termos =
        document.getElementById("termos");

    const mensagem =
        document.getElementById("msgCadastro");


    /* =====================================================
       VERIFICAR ELEMENTOS
    ====================================================== */

    if (!mensagem) {

        console.error(
            "Elemento #msgCadastro não encontrado."
        );

        return;
    }


    if (!nome) {

        mostrarErro(
            mensagem,
            "Campo nome não encontrado."
        );

        return;
    }


    if (!cpf) {

        mostrarErro(
            mensagem,
            "Campo CPF não encontrado."
        );

        return;
    }


    if (!dataNascimento) {

        mostrarErro(
            mensagem,
            "Campo data de nascimento não encontrado."
        );

        return;
    }


    if (!telefone) {

        mostrarErro(
            mensagem,
            "Campo telefone não encontrado."
        );

        return;
    }


    if (!email) {

        mostrarErro(
            mensagem,
            "Campo e-mail não encontrado."
        );

        return;
    }


    if (!senha || !confirmarSenha) {

        mostrarErro(
            mensagem,
            "Campos de senha não encontrados."
        );

        return;
    }


    if (!termos) {

        mostrarErro(
            mensagem,
            "Termos de uso não encontrados."
        );

        return;
    }


    /* =====================================================
       VALIDAÇÕES
    ====================================================== */

    if (nome.value.trim() === "") {

        mostrarErro(
            mensagem,
            "Digite seu nome completo."
        );

        nome.focus();

        return;
    }


    if (!validarCPF(cpf.value)) {

        mostrarErro(
            mensagem,
            "Digite um CPF válido."
        );

        cpf.focus();

        return;
    }


    if (dataNascimento.value === "") {

        mostrarErro(
            mensagem,
            "Informe sua data de nascimento."
        );

        dataNascimento.focus();

        return;
    }


    /*
       Mantém a regra de idade já definida
       pelo seu projeto.
    */

    if (!validarIdade(dataNascimento.value)) {

        mostrarErro(
            mensagem,
            "A idade informada não atende aos requisitos do serviço."
        );

        dataNascimento.focus();

        return;
    }


    if (!validarTelefone(telefone.value)) {

        mostrarErro(
            mensagem,
            "Digite um telefone válido."
        );

        telefone.focus();

        return;
    }


    if (!validarEmail(email.value)) {

        mostrarErro(
            mensagem,
            "Digite um e-mail válido."
        );

        email.focus();

        return;
    }


    if (senha.value.length < 8) {

        mostrarErro(
            mensagem,
            "A senha precisa ter pelo menos 8 caracteres."
        );

        senha.focus();

        return;
    }


    if (senha.value !== confirmarSenha.value) {

        mostrarErro(
            mensagem,
            "As senhas não são iguais."
        );

        confirmarSenha.focus();

        return;
    }


    if (!termos.checked) {

        mostrarErro(
            mensagem,
            "Você precisa aceitar os termos de uso."
        );

        termos.focus();

        return;
    }


    /* =====================================================
       PAGAMENTO
    ====================================================== */

    const pagamento =
        document.querySelector(
            'input[name="pagamento"]:checked'
        );


    if (!pagamento) {

        mostrarErro(
            mensagem,
            "Escolha uma forma de pagamento."
        );

        return;
    }


    /* =====================================================
       SUCESSO
    ====================================================== */

    mensagem.style.color = "#198754";

    mensagem.innerHTML = `
        ✓ Cadastro validado com sucesso!<br>
        Seus dados foram preenchidos corretamente.
    `;


    console.log(
        "Cadastro validado:",
        {
            nome: nome.value,
            cpf: cpf.value,
            nascimento: dataNascimento.value,
            telefone: telefone.value,
            email: email.value,
            pagamento: pagamento.value
        }
    );

}


/* =========================================================
   MOSTRAR ERRO
========================================================= */

function mostrarErro(elemento, mensagem) {

    if (!elemento) {
        return;
    }

    elemento.style.color = "#dc3545";
    elemento.innerText = mensagem;
}


/* =========================================================
   VALIDAR E-MAIL
========================================================= */

function validarEmail(email) {

    if (!email) {
        return false;
    }

    const regex =
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return regex.test(email.trim());
}


/* =========================================================
   VALIDAR TELEFONE
========================================================= */

function validarTelefone(telefone) {

    if (!telefone) {
        return false;
    }

    const numeros =
        telefone.replace(/\D/g, "");

    return (
        numeros.length >= 10 &&
        numeros.length <= 11
    );
}


/* =========================================================
   VALIDAR CPF
========================================================= */

function validarCPF(cpf) {

    if (!cpf) {
        return false;
    }

    cpf =
        cpf.replace(/\D/g, "");

    if (cpf.length !== 11) {
        return false;
    }

    if (/^(\d)\1+$/.test(cpf)) {
        return false;
    }


    /* Primeiro dígito */

    let soma = 0;

    for (let i = 0; i < 9; i++) {

        soma +=
            Number(cpf.charAt(i)) *
            (10 - i);

    }

    let resto =
        (soma * 10) % 11;

    if (resto === 10) {
        resto = 0;
    }

    if (
        resto !==
        Number(cpf.charAt(9))
    ) {
        return false;
    }


    /* Segundo dígito */

    soma = 0;

    for (let i = 0; i < 10; i++) {

        soma +=
            Number(cpf.charAt(i)) *
            (11 - i);

    }

    resto =
        (soma * 10) % 11;

    if (resto === 10) {
        resto = 0;
    }

   return (
        resto ===
        Number(cpf.charAt(10))
    );
}


/* =========================================================
   VALIDAR IDADE
========================================================= */

function validarIdade(data) {

    if (!data) {
        return false;
    }

    const nascimento =
        new Date(data + "T00:00:00");

    if (isNaN(nascimento.getTime())) {
        return false;
    }

    const hoje = new Date();

    let idade =
        hoje.getFullYear() -
        nascimento.getFullYear();

    const mes =
        hoje.getMonth() -
        nascimento.getMonth();


    if (
        mes < 0 ||
        (
            mes === 0 &&
            hoje.getDate() <
            nascimento.getDate()
        )
    ) {
        idade--;
    }

    return idade >= 18;
}


/* =========================================================
   MÁSCARA CPF
========================================================= */

function configurarMascaraCPF() {

    const campo =
        document.getElementById("cpf");

    if (!campo) {
        return;
    }

    campo.addEventListener(
        "input",
        function () {

            let valor =
                campo.value.replace(/\D/g, "");

            valor =
                valor.substring(0, 11);

            if (valor.length > 9) {

                valor =
                    valor.replace(
                        /^(\d{3})(\d{3})(\d{3})(\d{1,2}).*/,
                        "$1.$2.$3-$4"
                    );

            } else if (valor.length > 6) {

                valor =
                    valor.replace(
                        /^(\d{3})(\d{3})(\d{1,3}).*/,
                        "$1.$2.$3"
                    );

            } else if (valor.length > 3) {

                valor =
                    valor.replace(
                        /^(\d{3})(\d{1,3}).*/,
                        "$1.$2"
                    );

            }

            campo.value = valor;

        }
    );
}


/* =========================================================
   MÁSCARA TELEFONE
========================================================= */

function configurarMascaraTelefone() {

    const campo =
        document.getElementById("telefone");

    if (!campo) {
        return;
    }

    campo.addEventListener(
        "input",
        function () {

            let valor =
                campo.value.replace(/\D/g, "");

            valor =
                valor.substring(0, 11);


            if (valor.length <= 10) {

                valor =
                    valor.replace(
                        /^(\d{2})(\d)/,
                        "($1) $2"
                    );

                valor =
                    valor.replace(
                        /(\d{4})(\d)/,
                        "$1-$2"
                    );

            } else {

                valor =
                    valor.replace(
                        /^(\d{2})(\d)/,
                        "($1) $2"
                    );

                valor =
                    valor.replace(
                        /(\d{5})(\d)/,
                        "$1-$2"
                    );

            }

            campo.value = valor;

        }
    );
}


/* =========================================================
   MÁSCARA CEP
========================================================= */

function configurarMascaraCEP() {

    const campo =
        document.getElementById("cep");

    if (!campo) {
        return;
    }

    campo.addEventListener(
        "input",
        function () {

            let valor =
                campo.value.replace(/\D/g, "");

            valor =
                valor.substring(0, 8);

            if (valor.length > 5) {

                valor =
                    valor.replace(
                        /^(\d{5})(\d{1,3}).*/,
                        "$1-$2"
                    );

            }

            campo.value = valor;

        }
    );


    campo.addEventListener(
        "blur",
        buscarCEP
    );
}


/* =========================================================
   BUSCAR CEP
========================================================= */

async function buscarCEP() {

    const campoCEP =
        document.getElementById("cep");

    if (!campoCEP) {
        return;
    }

    const cep =
        campoCEP.value.replace(/\D/g, "");

    if (cep.length !== 8) {
        return;
    }


    try {

        const resposta =
            await fetch(
                `https://viacep.com.br/ws/${cep}/json/`
            );


        if (!resposta.ok) {

            throw new Error(
                "Não foi possível consultar o CEP."
            );

        }


        const dados =
            await resposta.json();


        if (dados.erro) {

            alert(
                "CEP não encontrado."
            );

            return;
        }


        const endereco =
            document.getElementById("endereco");

        const cidade =
            document.getElementById("cidade");

        const estado =
            document.getElementById("estado");


        if (endereco) {

            endereco.value =
                dados.logradouro || "";

        }


        if (cidade) {

            cidade.value =
                dados.localidade || "";

        }


        if (estado) {

            /*
               O estado do seu HTML é um SELECT.
               Portanto usamos value.
            */

            estado.value =
                dados.uf || "";

        }


    } catch (erro) {

        console.error(
            "Erro ao consultar CEP:",
            erro
        );

    }

}


/* =========================================================
   ONDE ASSISTIR
========================================================= */

function mostrarInfo(esporte) {

    const area =
        document.getElementById(
            "infoAssistir"
        );

    if (!area) {
        return;
    }


    const informacoes = {

        futebol: {
            icone: "⚽",
            titulo: "Futebol",
            texto:
                "Consulte os próximos jogos, canais de televisão, plataformas de streaming e informações dos estádios.",
            itens: [
                "📺 Canais esportivos",
                "🌐 Plataformas de streaming",
                "🏟️ Informações do estádio",
                "📍 Como chegar"
            ]
        },

        basquete: {
            icone: "🏀",
            titulo: "Basquete",
            texto:
                "Acompanhe jogos nacionais e internacionais e descubra onde assistir às partidas.",
            itens: [
                "📺 Transmissões esportivas",
                "🌐 Streaming",
                "🏟️ Arenas",
                "📍 Localização"
            ]
        },

        volei: {
            icone: "🏐",
            titulo: "Vôlei",
            texto:
                "Veja informações sobre partidas de vôlei, transmissões e locais dos jogos.",
            itens: [
                "📺 Onde assistir",
                "🌐 Streaming",
                "🏟️ Ginásios",
                "📍 Como chegar"
            ]
        },

        tenis: {
            icone: "🎾",
            titulo: "Tênis",
            texto:
                "Acompanhe os principais torneios e descubra onde assistir às partidas.",
            itens: [
                "🎾 Torneios",
                "📺 Transmissões",
                "🌐 Streaming",
                "📍 Locais"
            ]
        },

        formula1: {
            icone: "🏎️",
            titulo: "Fórmula 1",
            texto:
                "Acompanhe os grandes prêmios, horários, transmissões e circuitos.",
            itens: [
                "🏁 Grandes Prêmios",
                "📺 Transmissões",
                "🌐 Streaming",
                "🏎️ Circuitos"
            ]
        },

        lutas: {
            icone: "🥊",
            titulo: "Lutas",
            texto:
                "Confira eventos de boxe, MMA e outras modalidades de combate.",
            itens: [
                "🥊 Boxe",
                "🥋 MMA",
                "📺 Transmissões",
                "🌐 Streaming"
            ]
        },

        motogp: {
            icone: "🏍️",
            titulo: "MotoGP",
            texto:
                "Acompanhe corridas, classificações, horários e informações dos circuitos.",
            itens: [
                "🏍️ Corridas",
                "🏁 Classificação",
                "📺 Transmissões",
                "🏟️ Circuitos"
            ]
        },

        outros: {
            icone: "🏆",
            titulo: "Outros esportes",
            texto:
                "Explore diferentes modalidades esportivas e encontre informações sobre eventos e transmissões.",
            itens: [
                "🏊 Natação",
                "🚴 Ciclismo",
                "🏓 Tênis de mesa",
                "🏹 Outros"
            ]
        }

    };


    const info =
        informacoes[esporte];

    if (!info) {
        console.warn(
            "Esporte não encontrado:",
            esporte
        );
        return;
    }


    let lista = "";


    info.itens.forEach(
        function (item) {

            lista += `
                <div class="info-item">
                    ${item}
                </div>
            `;

        }
    );


    area.innerHTML = `

        <div class="info-conteudo">

            <div class="info-cabecalho">

                <span class="info-icone">
                    ${info.icone}
                </span>

                <div>

                    <h3>
                        ${info.titulo}
                    </h3>

                    <p>
                        ${info.texto}
                    </p>

                </div>

            </div>

            <div class="info-itens">
                ${lista}
            </div>

            <div class="info-futuro">

                📍 As informações de localização,
                horários e transmissões serão
                atualizadas automaticamente quando
                conectarmos as APIs esportivas.

            </div>

        </div>

    `;

}


/* =========================================================
   CAMPEONATOS
========================================================= */

function configurarCampeonatos() {

    const botoes =
        document.querySelectorAll(
            ".campeonato"
        );


    botoes.forEach(
        function (botao) {

            botao.addEventListener(
                "click",
                function () {

                    botoes.forEach(
                        function (item) {

                            item.classList.remove(
                                "ativo"
                            );

                        }
                    );


                    botao.classList.add(
                        "ativo"
                    );


                    const nome =
                        botao.innerText.trim();


                    const titulo =
                        document.querySelector(
                            ".tabela-container h3"
                        );


                    if (titulo) {

                        titulo.innerText =
                            nome;

                    }

                }
            );

        }
    );

}


/* =========================================================
   FILTROS
========================================================= */

function configurarFiltros() {

    const filtros =
        document.querySelectorAll(
            ".filtro"
        );


    filtros.forEach(
        function (filtro) {

            filtro.addEventListener(
                "click",
                function () {

                    filtros.forEach(
                        function (item) {

                            item.classList.remove(
                                "ativo"
                            );

                        }
                    );


                    filtro.classList.add(
                        "ativo"
                    );

                }
            );

        }
    );

}


/* =========================================================
   INICIALIZAÇÃO
========================================================= */

document.addEventListener(
    "DOMContentLoaded",
    function () {

        console.log(
            "Iniciando EasySport..."
        );


        iniciarCarrossel();

        configurarMascaraCPF();

        configurarMascaraTelefone();

        configurarMascaraCEP();

        configurarCampeonatos();

        configurarFiltros();


        console.log(
            "EasySport iniciado com sucesso!"
        );

    }
);

/* =========================================================
   EASYSPORT - WEBSOCKET
   Notificações de jogos em tempo real
========================================================= */

let conexaoWebSocket = null;


/* =========================================================
   CONECTAR AO SERVIDOR
========================================================= */

function conectarWebSocket() {

    console.log("[WEBSOCKET] Conectando...");

    try {

        conexaoWebSocket = new WebSocket(
            "ws://localhost:8765"
        );

        /* -------------------------------------------------
           CONEXÃO ABERTA
        ------------------------------------------------- */

        conexaoWebSocket.onopen = function () {

            console.log(
                "[WEBSOCKET] Conectado com sucesso!"
            );

            // Identificação do usuário
            const usuario = JSON.parse(
                localStorage.getItem("usuario")
            );

            if (usuario) {

                conexaoWebSocket.send(
                    JSON.stringify({
                        tipo: "identificacao",
                        usuario_id: usuario.id
                    })
                );

            }

            // Inicia o sistema de ping
            iniciarPingWebSocket();
        };


        /* -------------------------------------------------
           RECEBER MENSAGEM
        ------------------------------------------------- */

        conexaoWebSocket.onmessage = function (evento) {

            console.log(
                "[WEBSOCKET] Mensagem recebida:",
                evento.data
            );

            try {

                const dados = JSON.parse(
                    evento.data
                );

                processarNotificacao(
                    dados
                );

            } catch (erro) {

                console.error(
                    "[WEBSOCKET] "
                    + "Erro ao interpretar mensagem:",
                    erro
                );
            }
        };


        /* -------------------------------------------------
           ERRO
        ------------------------------------------------- */

        conexaoWebSocket.onerror = function (erro) {

            console.error(
                "[WEBSOCKET] Erro:",
                erro
            );
        };


        /* -------------------------------------------------
           CONEXÃO FECHADA
        ------------------------------------------------- */

        conexaoWebSocket.onclose = function () {

            console.log(
                "[WEBSOCKET] Conexão encerrada."
            );

            conexaoWebSocket = null;

            // Tenta reconectar depois de 5 segundos
            setTimeout(
                conectarWebSocket,
                5000
            );
        };

    } catch (erro) {

        console.error(
            "[WEBSOCKET] "
            + "Não foi possível conectar:",
            erro
        );
    }
}


/* =========================================================
   PROCESSAR NOTIFICAÇÃO
========================================================= */

function processarNotificacao(
    dados
) {

    console.log(
        "[NOTIFICAÇÃO]",
        dados
    );


    /* -----------------------------------------------------
       CONEXÃO
    ----------------------------------------------------- */

    if (dados.tipo === "conexao") {

        console.log(
            dados.mensagem
        );

        return;
    }


    /* -----------------------------------------------------
       PONG
    ----------------------------------------------------- */

    if (dados.tipo === "pong") {

        return;
    }


    /* -----------------------------------------------------
       IDENTIFICAÇÃO
    ----------------------------------------------------- */

    if (dados.tipo === "identificacao") {

        console.log(
            "[WEBSOCKET] "
            + "Usuário identificado."
        );

        return;
    }


    /* -----------------------------------------------------
       GOL
    ----------------------------------------------------- */

    if (dados.tipo === "gol") {

        mostrarNotificacaoGol(
            dados
        );

        return;
    }


    /* -----------------------------------------------------
       NOTIFICAÇÃO NORMAL
    ----------------------------------------------------- */

    mostrarNotificacao(
        dados
    );
}


/* =========================================================
   NOTIFICAÇÃO DE GOL
========================================================= */

function mostrarNotificacaoGol(
    dados
) {

    console.log(
        "⚽ GOL:",
        dados
    );


    // Som da notificação
    tocarSomNotificacao();


    // Mostra a notificação visual
    mostrarNotificacao(
        {
            tipo: "gol",

            titulo:
                dados.titulo || "⚽ GOL!",

            mensagem:
                dados.mensagem ||
                `⚽ GOL DO ${dados.time}!`,

            jogo_id:
                dados.jogo_id,

            placar:
                dados.placar,

            minuto:
                dados.minuto
        }
    );
}


/* =========================================================
   MOSTRAR NOTIFICAÇÃO
========================================================= */

function mostrarNotificacao(
    dados
) {

    let container =
        document.getElementById(
            "notificacoes-container"
        );


    /* -----------------------------------------------------
       CRIAR CONTAINER SE NÃO EXISTIR
    ----------------------------------------------------- */

    if (!container) {

        container =
            document.createElement(
                "div"
            );

        container.id =
            "notificacoes-container";

        document.body.appendChild(
            container
        );
    }


    /* -----------------------------------------------------
       CRIAR NOTIFICAÇÃO
    ----------------------------------------------------- */

    const notificacao =
        document.createElement(
            "div"
        );

    notificacao.className =
        "notificacao-esportiva";


    /* -----------------------------------------------------
       TÍTULO
    ----------------------------------------------------- */

    const titulo =
        document.createElement(
            "strong"
        );

    titulo.textContent =
        dados.titulo ||
        "EasySport";


    /* -----------------------------------------------------
       MENSAGEM
    ----------------------------------------------------- */

    const mensagem =
        document.createElement(
            "div"
        );

    mensagem.textContent =
        dados.mensagem ||
        "Nova atualização";


    /* -----------------------------------------------------
       PLACAR
    ----------------------------------------------------- */

    if (dados.placar) {

        const placar =
            document.createElement(
                "div"
            );

        placar.className =
            "notificacao-placar";

        placar.textContent =
            "Placar: " +
            dados.placar;

        notificacao.appendChild(
            placar
        );
    }


    /* -----------------------------------------------------
       MINUTO
    ----------------------------------------------------- */

    if (
        dados.minuto !== undefined &&
        dados.minuto !== null
    ) {

        const minuto =
            document.createElement(
                "div"
            );

        minuto.className =
            "notificacao-minuto";

        minuto.textContent =
            dados.minuto + "'";

        notificacao.appendChild(
            minuto
        );
    }


    notificacao.prepend(
        titulo
    );

    notificacao.appendChild(
        mensagem
    );


    /* -----------------------------------------------------
       ADICIONAR NA TELA
    ----------------------------------------------------- */

    container.appendChild(
        notificacao
    );


    /* -----------------------------------------------------
       ANIMAÇÃO
    ----------------------------------------------------- */

    setTimeout(
        function () {

            notificacao.classList.add(
                "mostrar"
            );

        },
        50
    );


    /* -----------------------------------------------------
       REMOVER DEPOIS DE 8 SEGUNDOS
    ----------------------------------------------------- */

    setTimeout(
        function () {

            notificacao.classList.remove(
                "mostrar"
            );

            setTimeout(
                function () {

                    notificacao.remove();

                },
                500
            );

        },
        8000
    );
}


/* =========================================================
   SOM DA NOTIFICAÇÃO
========================================================= */

function tocarSomNotificacao() {

    try {

        const contexto =
            new (
                window.AudioContext ||
                window.webkitAudioContext
            )();

        const oscilador =
            contexto.createOscillator();

        const ganho =
            contexto.createGain();

        oscilador.connect(
            ganho
        );

        ganho.connect(
            contexto.destination
        );

        oscilador.frequency.value =
            800;

        ganho.gain.setValueAtTime(
            0.2,
            contexto.currentTime
        );

        ganho.gain.exponentialRampToValueAtTime(
            0.01,
            contexto.currentTime + 0.5
        );

        oscilador.start();

        oscilador.stop(
            contexto.currentTime + 0.5
        );

    } catch (erro) {

        console.log(
            "[SOM] "
            + "Não foi possível reproduzir o som."
        );
    }
}


/* =========================================================
   PING
========================================================= */

function iniciarPingWebSocket() {

    setInterval(
        function () {

            if (
                conexaoWebSocket &&
                conexaoWebSocket.readyState ===
                WebSocket.OPEN
            ) {

                conexaoWebSocket.send(
                    JSON.stringify({
                        tipo: "ping"
                    })
                );
            }

        },
        30000
    );
}


/* =========================================================
   INICIAR WEBSOCKET
========================================================= */

document.addEventListener(
    "DOMContentLoaded",
    function () {

        conectarWebSocket();

    }
);