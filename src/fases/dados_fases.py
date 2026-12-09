from constants import LARGURA, ALTURA

FASES = [
    # FASE 1
    {
        "cenario": "assets/images/cenario_1_cin.jpg",
        "plataformas": [
            (620, 480, 200, 25),
        ],
        "coletaveis": [
            ("ponto", 720, 455),
        ],
        "inimigos": [],
    },

    # FASE 2
    {
        "cenario": "assets/images/cenario_2_niate.jpg",
        "plataformas": [
            # Plataforma central
            (LARGURA // 2 - 130, ALTURA - 95, 260, 25),
            # Plataforma alta à direita (95px acima da central -> alcance via plataforma central)
            (LARGURA - 230, ALTURA - 190, 190, 25),
        ],
        "coletaveis": [
            # 2 coletáveis de ponto nas pontas da plataforma central
            ("ponto", LARGURA // 2 - 80, ALTURA - 115),
            ("ponto", LARGURA // 2 + 80, ALTURA - 115),
            # Coletável "Limite" (Roxo - força de pulo) na plataforma alta da direita
            ("pulo", LARGURA - 135, ALTURA - 210),
            # Coletável de Vida no chão à direita
            ("vida", LARGURA - 90, ALTURA - 20),
        ],
        "inimigos": [
            # Inimigo no chão à esquerda (com margem segura da borda de entrada)
            (180, ALTURA - 40),
            # Inimigo patrulhando em cima da plataforma central
            (LARGURA // 2, ALTURA - 135),
        ],
    },

    # FASE 3
    {
        "cenario": "assets/images/cenario_3_ccen.jpeg",
        "plataformas": [
            # Plataforma central-esquerda
            (LARGURA // 2 - 220, ALTURA - 95, 200, 25),
            # Plataforma central-direita
            (LARGURA // 2 + 20, ALTURA - 95, 200, 25),
            # Plataforma superior esquerda
            (40, ALTURA - 190, 180, 25),
            # Plataforma superior direita
            (LARGURA - 220, ALTURA - 190, 180, 25),
        ],
        "coletaveis": [
            # Coletável "Derivada" (Laranja - dano) no meio da plataforma superior esquerda
            ("dano", 130, ALTURA - 210),
            # Coletável de Vida no meio da plataforma superior direita
            ("vida", LARGURA - 130, ALTURA - 210),
            # 1 coletável de ponto em cada plataforma central
            ("ponto", LARGURA // 2 - 120, ALTURA - 115),
            ("ponto", LARGURA // 2 + 120, ALTURA - 115),
            # 3 coletáveis de ponto espalhados pelo chão
            ("ponto", 140, ALTURA - 20),
            ("ponto", LARGURA // 2, ALTURA - 20),
            ("ponto", LARGURA - 140, ALTURA - 20),
        ],
        "inimigos": [
            # 1 inimigo na plataforma central-esquerda
            (LARGURA // 2 - 140, ALTURA - 135),
            # 1 inimigo na plataforma central-direita
            (LARGURA // 2 + 100, ALTURA - 135),
        ],
    },

    # FASE 4
    {
        "cenario": "assets/images/cenario_4_corredores.jpeg",
        "plataformas": [
            # 3 blocos de parkour subindo para a direita
            (130, ALTURA - 95, 70, 25),   # Bloco 1 (baixo)
            (265, ALTURA - 185, 70, 25),  # Bloco 2 (médio)
            (400, ALTURA - 275, 70, 25),  # Bloco 3 (alto)
            # Plataforma logo após o bloco mais alto (com inimigo)
            (520, ALTURA - 275, 190, 25),
            # Plataforma final após o vão (com coletável Integral)
            (810, ALTURA - 275, 140, 25),
        ],
        "coletaveis": [
            # 1 coletável de ponto em cima de cada bloco do parkour
            ("ponto", 165, ALTURA - 115),
            ("ponto", 300, ALTURA - 205),
            ("ponto", 435, ALTURA - 295),
            # Coletável "Integral" (Azul - velocidade) na plataforma após o vão
            ("velocidade", 880, ALTURA - 295),
        ],
        "inimigos": [
            # Inimigo patrulhando na plataforma logo após o parkour
            (615, ALTURA - 315),
        ],
    },

    # FASE 5 (Arena do Boss Final)
    {
        "cenario": "assets/images/cenario_5_sala_de_aula.jpeg",
        "plataformas": [
            # Plataforma 1 (lado esquerdo, pouco elevada)
            (60, ALTURA - 105, 190, 25),
            # Plataforma 2 (lado esquerdo, mais elevada e escalonada para facilitar o pulo)
            (110, ALTURA - 205, 190, 25),
        ],
        "coletaveis": [
            # Coletável de cura (Vida) no meio da Plataforma 1
            ("vida", 155, ALTURA - 125),
            # Coletável de cura (Vida) no meio da Plataforma 2
            ("vida", 205, ALTURA - 225),
        ],
        "inimigos": [
            # 1 inimigo patrulhando na Plataforma 1
            (155, ALTURA - 145),
            # 1 inimigo patrulhando na Plataforma 2
            (205, ALTURA - 245),
        ],
        # Descomente e ajuste quando a classe do Boss estiver pronta:
        # "boss": (LARGURA - 180, ALTURA - 120),
    },
]
