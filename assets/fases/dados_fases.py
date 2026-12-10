from constants import LARGURA, ALTURA

FASES = [

    # TELA INICIAL
    {   "cenario" : "assets/images/cenario_ufpe_inicial.jpg",
        "plataformas" : [(700, 500, 100, 25),],
        "coletaveis" : [("ponto", 750, 475),],
        "inimigos" : [],
     },

    # FASE 1
    {
        "cenario": "assets/images/cenario_1_cin.jpg",
        "plataformas": [
            (620, 480, 200, 25),
        ],
        "coletaveis": [
            ("ponto", 300, 575), #ponto no inicio e no chão
            ("ponto", 720, 455), #ponto em cima da plataforma
            ("ponto", 720, 575), #ponto no fim e no chão
        ],
        "inimigos": [(700, ALTURA - 40, "limite"), (720, 495, "limite"),],
    },

    # FASE 2
    {
        "cenario": "assets/images/cenario_2_niate.jpg",
        "plataformas": [
            # Plataforma central
            (LARGURA // 2 - 130, ALTURA - 95, 260, 25),
            # Plataforma alta à direita
            (LARGURA - 230, ALTURA - 190, 190, 25),
            # Plataforma alta á esquerda
            (40, ALTURA - 190, 190, 25),
            # Platforma alta no centro
            (LARGURA // 2 - 100, ALTURA - 350, 200, 25),
        ],
        "coletaveis": [
            # 2 coletáveis de ponto nas pontas da plataforma central
            ("ponto", LARGURA // 2 - 80, ALTURA - 115),
            ("ponto", LARGURA // 2 + 80, ALTURA - 115),
            # Coletável "Limite" (Roxo - força de pulo) na plataforma alta da direita
            ("pulo", LARGURA - 135, ALTURA - 210),
            # 1 coletável de ponto na plataforma mais alta
            ("ponto", LARGURA // 2, ALTURA - 370),
            # 1 coletável de ponto na plataforma alta à esquerda
            ("ponto", 135, ALTURA - 210),

        ],
        "inimigos": [
            # Inimigos no chão à esquerda e à direita
            (180, ALTURA - 40, "limite"), (820, ALTURA - 40, "limite"),
            # Inimigo patrulhando em cima da plataforma central
            (LARGURA // 2, ALTURA - 135, "limite"),
        ],
    },

    # FASE 3
    {
        "cenario": "assets/images/cenario_3_ccen.jpeg",
        "plataformas": [
            # Plataforma central-esquerda
            (LARGURA // 2 - 230, ALTURA - 95, 200, 25),
            # Plataforma central-direita
            (LARGURA // 2 + 30, ALTURA - 95, 200, 25),
            # Plataforma superior esquerda
            (40, ALTURA - 190, 100, 25),
            # Plataforma superior direita
            (LARGURA - 140, ALTURA - 190, 100, 25),
            #parkour meia altura a esquerda
            (LARGURA // 2 - 230, ALTURA - 290, 50, 25),
            #parkour meia altura a direita
            (LARGURA // 2 + 180, ALTURA - 290, 50, 25),
            #plataforma mais alta no centro
            (LARGURA // 2 - 50, ALTURA - 390, 100, 25),
        ],
        "coletaveis": [
            # Coletável "Derivada" (Laranja - dano) no meio da plataforma superior esquerda
            ("dano", LARGURA // 2, ALTURA - 415),
            # 1 coletável de ponto em cada plataforma central
            ("ponto", LARGURA // 2 - 130, ALTURA - 115),
            ("ponto", LARGURA // 2 + 130, ALTURA - 115),

            # 1 coletável de ponto em cada plataforma lateral
            ("ponto", 90, ALTURA - 210),
            ("ponto", LARGURA - 90, ALTURA - 210),

            # 1 coletável de vida no meio das plataformas
            ("vida", LARGURA // 2, ALTURA - 20),

        ],
        "inimigos": [
            # 1 inimigo na plataforma central-esquerda
            (LARGURA // 2 - 140, ALTURA - 135, "derivada"),
            # 1 inimigo na plataforma central-direita
            (LARGURA // 2 + 100, ALTURA - 135, "derivada"),
            # 1 inimigo no chão
            (LARGURA // 2, ALTURA - 40, "derivada"),
        ],
    },

    # FASE 4
    {
        "cenario": "assets/images/cenario_4_corredores.jpeg",
        "plataformas": [
            # 3 plataformas centrais para pakour
            (LARGURA // 2 - 100, ALTURA - 100, 200, 25),
            (LARGURA // 2 - 100, ALTURA - 250, 200, 25),
            (LARGURA // 2 - 100, ALTURA - 400, 200, 25),

            # 2 plataformas laterais no alto
            (50, ALTURA - 400, 200, 25),
            (750, ALTURA - 400, 200, 25),
            
        ],
        "coletaveis": [
            # 1 coletável de ponto em cada plataforma central
            ("ponto", LARGURA // 2, ALTURA - 125),
            ("ponto", LARGURA // 2, ALTURA - 275),
            ("ponto", LARGURA // 2, ALTURA - 425),

            # 1 coletável de vida na plataforma alta á esquerda
            ("vida", 150, ALTURA - 425),

            # 1 coletável de velocidade na plataforma alta à direita
            ("velocidade", 850, ALTURA - 425),
            
        ],
        "inimigos": [
            # 1 inimigo em cada plataforma
            (LARGURA // 2, ALTURA - 140, "integral"),
            (LARGURA // 2, ALTURA - 290, "integral"),
            (LARGURA // 2, ALTURA - 440, "integral"),
            (150,  ALTURA - 440, "integral"),
            (850,  ALTURA - 440, "integral"),
            
        ],
    },

    # FASE 5 (Arena do Boss Final)
    {
        "cenario": "assets/images/cenario_5_sala_de_aula.jpeg",
        "plataformas": [],
        "coletaveis": [],
        "inimigos": [],
    },
]