# Pedometer in Brazilian Portuguese ("você", as in the app and the App Store
# text). Keys are explained in content/unfollowers/en.py; facts to keep true are
# in en.py. App words from Shared/Localizable.xcstrings (Conectar, Caminhada,
# Corrida, Trilha, Treinos, Trajeto, Registrar, Permitir acesso, Salvar no Apple
# Saúde, Adicionar aos Treinos, Salvar como Trajeto, Fora do trajeto, Metas
# diárias, Apoiar o Pedometer, Ajustes); iOS and watchOS words are Apple's
# Brazilian Portuguese (Tela Bloqueada, Tela de Início, Arquivos, complicações,
# mostrador; a hike is saved as an "exercício de trilha").
# 1.10: Adicionar a Foto ou Vídeo, Dados, Compartilhar, Remover o nome do app.
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "pt-BR.py"))["L"]["ui"]

L = {
    "name": "Português (Brasil)",
    "path": "pt-br/",
    "og_locale": "pt_BR",
    "also": ["pt"],
    "ui": {**_ui, "summary": "Widgets da Tela Bloqueada"},
    "page": {
        "shots_dir": "pt-BR",
        "tagline": "Seus passos na Tela Bloqueada.",
        "pricing": "Grátis",
        "intro": (
            "Passos, distância e andares subidos, em números e gráficos claros.",
            "O Pedometer lê o Apple Saúde e coloca a contagem de hoje na sua Tela Bloqueada "
            "e na Tela de Início. Seu iPhone conta seus passos sozinho, e se você usa um "
            "Apple Watch, os passos dele também contam. Ele também registra caminhadas, "
            "corridas e trilhas no seu iPhone ou no seu Apple Watch.",
        ),
        "features": [
            ("Hoje",
             "Seus passos ao lado da sua meta, com quanto falta. Distância e andares ao lado "
             "das metas deles, com energia ativa e velocidade de caminhada."),
            ("Caminhadas, corridas e trilhas",
             "Registre uma caminhada, corrida ou trilha com GPS: seu trajeto no mapa, com "
             "velocidade ou ritmo, altitude, subida e calorias. Cada uma é salva no Apple "
             "Saúde com o trajeto."),
            ("Apple Watch",
             "Seus passos de hoje ao lado da sua meta, com distância, andares subidos, "
             "energia ativa e o seu dia hora a hora. Registre uma caminhada, corrida ou "
             "trilha direto do pulso. Ela é salva no Apple Saúde e aparece em Treinos no seu "
             "iPhone. As complicações mostram seus passos, sua distância ou os andares "
             "subidos no mostrador."),
            ("Frequência cardíaca ao vivo",
             "Com AirPods Pro 3, Powerbeats Pro 2 ou uma cinta cardíaca Bluetooth, você vê "
             "sua frequência cardíaca ao vivo (iOS 26)."),
            ("Na Tela Bloqueada",
             "Durante o percurso, tempo, distância, velocidade, batimentos e calorias "
             "ficam na Tela Bloqueada, com um botão de pausa."),
            ("Compartilhe uma caminhada",
             "Uma imagem de cada caminhada, corrida ou trilha, com o mapa e seus números, "
             "para qualquer app."),
            ("Seu trajeto em uma foto ou um vídeo",
             "Coloque o traçado de uma caminhada, corrida ou trilha em uma foto ou um vídeo "
             "seu, com sua distância e seu tempo. Em um vídeo, o traçado se desenha sozinho "
             "durante a reprodução. O que você compartilha mostra o nome do app, e você "
             "pode removê-lo com uma compra única."),
            ("Arquivos GPX e trajetos",
             "Adicione aos Treinos um arquivo GPX com horários como caminhada, corrida ou "
             "trilha, ou salve qualquer arquivo GPX como trajeto. No iPhone, o mapa mostra o "
             "trajeto enquanto você registra, com a distância que falta quando você já está "
             "nele."),
            ("Treinos do Apple Saúde",
             "Em Treinos também aparecem as caminhadas, corridas e trilhas que o seu Apple "
             "Watch e outros apps salvam no Apple Saúde. Abra uma para ver os dados e "
             "gráficos, e o trajeto, se houver."),
            ("Suas metas",
             "Defina uma meta diária de passos, distância e andares. Elas começam em 10.000 "
             "passos, 8 km e 10 andares."),
            ("Histórico",
             "Um gráfico por número para a última semana, mês ou ano, com a média diária e "
             "a variação em relação ao período anterior."),
            ("Widgets da Tela Bloqueada",
             "Passos e distância, cada um num anel que se fecha na sua meta, e andares, com "
             "um bonequinho que sobe uma escada. Outros quatro widgets também podem ser "
             "adicionados à Tela Bloqueada: Barras por hora, Carimbos, Hora da meta e Última "
             "caminhada."),
            ("Widgets da Tela de Início",
             "Há oito widgets para escolher, cada um claro, escuro ou automático. “Hoje” é o "
             "mesmo cartão do app, pequeno, médio ou grande, e só com os passos, se preferir. "
             "Os outros vêm em tamanho pequeno e médio. “Carimbos” e “Hora da meta” também vêm "
             "em grande."),
            ("Widgets para a sua meta",
             "“Anel” se fecha quando seus passos chegam à meta. “Nível” mostra seus passos como "
             "um nível que sobe em direção a ela. “Carimbos” é uma página do mês com um "
             "carimbo para cada dia em que você atinge sua meta de passos. “Hora da meta” "
             "mostra quando você provavelmente vai chegar lá, se o resto do dia for como um "
             "dia típico."),
            ("Widgets para o seu dia",
             "“Barras por hora” mostra os passos de hoje hora a hora, com o resto de um dia "
             "típico em cinza. “Sky Line” mostra quantos passos faltam hoje, sob um céu que "
             "acompanha o sol. “Última caminhada” mostra a última caminhada, corrida ou trilha "
             "que você registrou com o iPhone, junto com o trajeto."),
            ("Por hora",
             "Os passos de hoje hora a hora, ao lado do seu dia típico das últimas quatro "
             "semanas."),
            ("Recordes",
             "Totais de cada mês e ano, e seu melhor dia, semana e mês em passos, andares e "
             "velocidade de caminhada."),
            ("Sua cor",
             "Grafite, azul, verde, laranja, rosa ou roxo para as barras de meta, os "
             "gráficos e os widgets da Tela de Início."),
        ],
        "privacy_title": "Nada é enviado.",
        "privacy": [
            "Lê o Apple Saúde e grava nele só as caminhadas, corridas e trilhas que você "
            "registra e, se você pedir, as atividades importadas.",
            "Sua localização só é usada enquanto você registra e fica no seu iPhone e no "
            "seu Apple Watch.",
            "Tudo é contado e guardado no seu iPhone e no seu Apple Watch, e os arquivos GPX "
            "são lidos no seu iPhone.",
            "As fotos e os vídeos com seu trajeto são feitos no seu iPhone e só vão para "
            "onde você os enviar.",
            "Sem conta, sem análise, sem rastreamento.",
        ],
        "note": "O Pedometer não é um dispositivo médico e não dá conselhos médicos.",
        "shots": [
            "Seus passos na Tela Bloqueada: um widget contador de passos em três formatos, com distância e andares ao lado.",
            "Cada passo conta: lê o Apple Saúde e inclui os passos do Apple Watch.",
            "Caminhe, corra e faça trilha: registre seu trajeto com GPS ou siga um trajeto de um arquivo GPX.",
            "Ao vivo, e depois compartilhe: seus dados na Tela Bloqueada e uma imagem do trajeto para qualquer app.",
            "Seu trajeto em um vídeo: o traçado se desenha sozinho durante o vídeo.",
            "Ou em uma foto: com a distância, o ritmo e o tempo.",
            "Também na sua Tela de Início: oito widgets, entre eles um anel de meta, passos por hora e sua última caminhada.",
            "Seu dia, hora a hora: os passos de hoje ao lado de um dia típico.",
            "Meta batida, dia após dia: um calendário marca cada dia em que você bate a meta de passos.",
            "Escolha a sua cor: seis cores para as barras, os gráficos e os widgets.",
            "Sua semana em um relance: barras diárias, a média e a variação.",
            "Nada é enviado: sem conta, sem rastreamento.",
        ],
    },
    "guide_link": "Como colocar um contador de passos na Tela Bloqueada do iPhone",
    "faq": [
        ("Existe um contador de passos grátis para iPhone sem assinatura?", [
            "O Pedometer é grátis, sem assinatura e sem conta. Ele mostra seus passos, a "
            "distância e os andares subidos em números e gráficos claros, e os coloca como "
            "widgets na Tela Bloqueada e na Tela de Início. Também registra caminhadas, "
            "corridas e trilhas com GPS e tem um app para o Apple Watch. Uma gorjeta "
            "opcional não desbloqueia nada. [Ver na App Store](store).",
        ]),
        ("Como mostro meus passos na Tela Bloqueada do iPhone?", [
            [
                "Instale o Pedometer, abra e toque em **Conectar** para ele poder ler o "
                "Apple Saúde.",
                "Toque e segure a Tela Bloqueada, toque em **Personalizar** e escolha a Tela "
                "Bloqueada.",
                "Toque na área de widgets abaixo do relógio, escolha **Pedometer** e "
                "adicione passos, distância ou andares subidos.",
                "Toque em **OK**.",
            ],
            "Os widgets de passos e distância ficam num anel que se fecha na sua meta. Outros "
            "quatro widgets também podem ser adicionados à Tela Bloqueada: Barras por hora, "
            "Carimbos, Hora da meta e Última caminhada. [Guia passo a passo](guide).",
        ]),
        ("Preciso de um Apple Watch?", [
            "Não. Seu iPhone conta seus passos sozinho quando você o leva com você, e "
            "registra caminhadas, corridas e trilhas sem relógio. Se você também usa um "
            "Apple Watch, o Pedometer lê o Apple Saúde, que junta os passos dos dois sem "
            "contar duas vezes.",
        ]),
        ("O Pedometer tem app para o Apple Watch?", [
            "Sim. O app no Apple Watch mostra seus passos de hoje ao lado da sua meta, com "
            "distância, andares subidos e energia ativa, e o seu dia hora a hora. Ele usa as "
            "metas e a cor definidas no seu iPhone. Para registrar uma caminhada, corrida ou "
            "trilha no relógio, role até **Registrar** e toque em **Caminhada**, **Corrida** "
            "ou **Trilha**. Cada uma é salva no Apple Saúde e aparece em **Treinos** no seu "
            "iPhone. As complicações mostram seus passos, sua distância ou os andares "
            "subidos no mostrador.",
        ]),
        ("Ele registra caminhadas, corridas e trilhas com GPS?", [
            "Sim. Abra **Treinos** e toque em **Caminhada**, **Corrida** ou **Trilha**. O "
            "mapa desenha seu trajeto e mostra tempo, distância, velocidade ou ritmo, "
            "calorias, altitude e subida. Durante o percurso, os números ficam na Tela "
            "Bloqueada com um botão de pausa. Cada uma é salva no Apple Saúde com o "
            "trajeto, e uma trilha é salva como um exercício de trilha. Você também pode "
            "compartilhar uma imagem da atividade ou colocar seu trajeto em uma foto ou um "
            "vídeo.",
        ]),
        ("Como coloco meu trajeto em uma foto ou um vídeo?", [
            [
                "Em **Treinos**, abra uma caminhada, corrida ou trilha que tenha trajeto.",
                "Toque em **Adicionar a Foto ou Vídeo** e escolha uma foto ou um vídeo.",
                "Arraste o traçado ou os números para movê-los, use dois dedos para mudar o "
                "tamanho e escolha uma cor para o traçado.",
                "Toque em **Compartilhar** para salvar ou enviar o resultado.",
            ],
            "Também funciona com os treinos que o seu Apple Watch e outros apps salvam no "
            "Apple Saúde com o trajeto. Em um vídeo, o traçado se desenha sozinho durante a "
            "reprodução. Os números são sua distância e seu tempo, além do ritmo, dos "
            "passos ou da subida. Toque em **Dados** se não quiser mostrá-los. O resultado "
            "mostra o nome do app, e você pode removê-lo com uma compra única.",
        ]),
        ("O Pedometer mostra os treinos do Apple Saúde?", [
            "Sim. Em **Treinos** também aparecem as caminhadas, corridas e trilhas que o seu "
            "Apple Watch e outros apps salvam no Apple Saúde. Se o Pedometer pedir, toque em "
            "**Permitir acesso** para ele poder lê-las. Abra uma para ver os dados e "
            "gráficos, e o trajeto, se houver.",
        ]),
        ("Posso importar um arquivo GPX?", [
            "Sim. Abra um arquivo GPX no Pedometer pelo app Arquivos, pelo Mail, por AirDrop "
            "ou por outro app, ou toque no botão de importar no topo de **Treinos**. Se o "
            "arquivo tiver horários, escolha **Caminhada**, **Corrida** ou **Trilha**, ative "
            "**Salvar no Apple Saúde** se quiser a atividade lá também e toque em "
            "**Adicionar aos Treinos**. Ela é adicionada como uma atividade passada. "
            "Qualquer arquivo GPX também pode ser salvo com **Salvar como Trajeto**. Um "
            "arquivo sem horários, ou de um passeio de bicicleta ou de carro, só pode ser "
            "salvo como trajeto.",
        ]),
        ("Posso seguir um trajeto com o Pedometer?", [
            "Sim, no iPhone. Primeiro salve um arquivo GPX como trajeto. Em **Treinos**, "
            "toque em **Trajeto** abaixo dos botões para começar, escolha o trajeto e depois "
            "toque em **Caminhada**, **Corrida** ou **Trilha**. O mapa mostra o trajeto "
            "enquanto você registra. Um rótulo mostra a distância até o início, depois a "
            "distância que falta quando você já está no trajeto, ou **Fora do trajeto** se "
            "você sair dele.",
        ]),
        ("Ele mostra minha frequência cardíaca sem Apple Watch?", [
            "Sim, no iOS 26. Com AirPods Pro 3, Powerbeats Pro 2 ou uma cinta cardíaca "
            "Bluetooth, você vê sua frequência cardíaca ao vivo durante uma caminhada, "
            "corrida ou trilha.",
        ]),
        ("Posso mudar minha meta diária de passos?", [
            "Sim. Em **Metas diárias** você define metas de passos, distância e andares. "
            "Elas começam em 10.000 passos, 8 km e 10 andares. Os anéis dos widgets se fecham "
            "nas suas metas.",
        ]),
        ("O Pedometer é grátis mesmo?", [
            "Sim. Todos os recursos são grátis e não há assinatura. As fotos, os vídeos e "
            "as imagens do mapa que você compartilha mostram o nome do app, e você pode "
            "removê-lo com uma compra única em **Ajustes** › **Remover o nome do app**. Em "
            "**Ajustes** › **Apoiar o Pedometer** você pode deixar uma gorjeta, se quiser. "
            "Ela é opcional e não desbloqueia nada.",
        ]),
        ("O Pedometer envia meus dados de saúde?", [
            "Não. Tudo é contado e guardado no seu iPhone e no seu Apple Watch, e nada é "
            "enviado. O Pedometer lê o Apple Saúde e grava nele só as caminhadas, corridas "
            "e trilhas que você registra e, se você pedir, as atividades importadas. Os "
            "arquivos GPX são lidos no seu iPhone, e as fotos e os vídeos com seu trajeto "
            "também são feitos nele. Sua localização só é usada enquanto você registra. Sem "
            "conta, sem análise, sem rastreamento. [Política de privacidade (em "
            "inglês)](privacy).",
        ]),
    ],
    "guide": {
        "slug": "contador-de-passos-tela-bloqueada",
        "title": "Como colocar um contador de passos na Tela Bloqueada do iPhone",
        "description": "Passo a passo: adicione um widget contador de passos grátis à Tela "
                       "Bloqueada e à Tela de Início do iPhone, com distância e andares ao "
                       "lado. Sem Apple Watch e sem assinatura.",
        "lead": "Seu iPhone já conta seus passos. O Pedometer coloca esse número na Tela "
                "Bloqueada, para você ver toda vez que pega o celular. Leva cerca de um "
                "minuto, e você não precisa de um Apple Watch.",
        "choose": [
            ("Passos", "Num anel que se fecha na sua meta"),
            ("Distância", "Num anel, em km ou milhas"),
            ("Andares subidos", "Um bonequinho sobe uma escada"),
        ],
        "steps": [
            ("Instale o Pedometer",
             "Baixe o [Pedometer na App Store](store). É grátis e não pede conta."),
            ("Conecte o Apple Saúde",
             "Abra o Pedometer e toque em **Conectar**. Permita a leitura de passos, "
             "distância e andares subidos. Seu iPhone sempre contou esses dados, então seu "
             "histórico aparece na hora."),
            ("Defina suas metas",
             "Escolha uma meta diária de passos, distância e andares em **Metas diárias**. "
             "Os anéis dos widgets se fecham quando você chega lá."),
            ("Edite a Tela Bloqueada",
             "Bloqueie o iPhone, desperte-o e toque e segure a Tela Bloqueada. Toque em "
             "**Personalizar** e escolha a Tela Bloqueada."),
            ("Adicione o widget",
             "Toque na área de widgets abaixo do relógio. Encontre **Pedometer** na lista e "
             "toque em passos, distância ou andares subidos. Você pode adicionar mais de um. "
             "Barras por hora, Carimbos, Hora da meta e Última caminhada estão na mesma lista."),
            ("Toque em OK",
             "Seus passos agora estão na Tela Bloqueada e se atualizam ao longo do dia."),
            ("Coloque também na Tela de Início",
             "Toque e segure uma área vazia da Tela de Início, toque em **Editar** e depois "
             "em **Adicionar Widget**. Busque Pedometer e deslize até o widget e o tamanho que "
             "quiser. São oito widgets: Hoje, Anel, Barras por hora, Sky Line, Nível, Carimbos, "
             "Hora da meta e Última caminhada. O widget “Hoje” grande mostra também o dia hora "
             "a hora."),
        ],
        "tips": [
            ("Claro, escuro ou só passos",
             "Toque e segure um widget da Tela de Início e escolha **Editar Widget** para "
             "deixá-lo claro ou escuro. No widget “Hoje”, você também pode deixar só os "
             "passos."),
            ("Escolha uma cor",
             "Grafite, azul, verde, laranja, rosa ou roxo, para as barras de meta, os "
             "gráficos e os widgets da Tela de Início."),
            ("Vai caminhar?",
             "Abra **Treinos** e toque em **Caminhada**, **Corrida** ou **Trilha** para "
             "registrar seu trajeto com GPS. Os números ficam na Tela Bloqueada durante o "
             "percurso."),
            ("Também no Apple Watch",
             "As complicações do Pedometer mostram seus passos, sua distância ou os andares "
             "subidos no mostrador. Adicione uma quando editar o mostrador."),
            ("Nada é enviado",
             "O Pedometer não tem conta. Ele lê o Apple Saúde e guarda tudo no seu iPhone e "
             "no seu Apple Watch."),
        ],
        "updated": "Escrito para o Pedometer 1.9 no iOS 26, dezembro de 2026.",
        "cta_title": "Seus passos num relance",
        "cta_text": "Um contador de passos grátis para a Tela Bloqueada, a Tela de Início e "
                    "o Apple Watch, com caminhadas, corridas e trilhas no mapa. Sem conta, "
                    "sem assinatura.",
    },
}
