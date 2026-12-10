import pygame
from constants import (
    FONTE, LARGURA, ALTURA,
    PRETO, BRANCO, CINZA_CLARO, CINZA_ESCURO, DOURADO
)


class Botao:
    """Botão retangular com efeito de hover e clique."""

    def __init__(self, texto, centro_x, centro_y, largura=280, altura=60):
        self.texto = texto
        self.rect = pygame.Rect(0, 0, largura, altura)
        self.rect.center = (centro_x, centro_y)
        self.fonte = pygame.font.Font(FONTE, 28)

    def esta_com_mouse(self, pos_mouse):
        return self.rect.collidepoint(pos_mouse)

    def draw(self, tela, destacado=False):
        # destacado = mouse em cima OU botão selecionado pelo teclado
        cor_fundo = CINZA_CLARO if destacado else CINZA_ESCURO
        cor_borda = DOURADO if destacado else BRANCO

        pygame.draw.rect(tela, cor_fundo, self.rect, border_radius=8)
        pygame.draw.rect(tela, cor_borda, self.rect, width=3, border_radius=8)

        texto = self.fonte.render(self.texto, True, cor_borda)
        tela.blit(texto, texto.get_rect(center=self.rect.center))


class TelaBotoes:
    """Base para telas com uma lista vertical de botões (menu, pausa, game over...).
    handle_event() devolve a ação (string) do botão escolhido, ou None."""

    def __init__(self, opcoes, y_inicial, espacamento=80):
        cx = LARGURA // 2
        self.botoes = [
            (acao, Botao(texto, cx, y_inicial + i * espacamento))
            for i, (acao, texto) in enumerate(opcoes)
        ]
        self.selecionado = 0  # índice do botão selecionado pelo teclado

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            for i, (_, botao) in enumerate(self.botoes):
                if botao.esta_com_mouse(event.pos):
                    self.selecionado = i

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for acao, botao in self.botoes:
                if botao.esta_com_mouse(event.pos):
                    return acao

        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selecionado = (self.selecionado - 1) % len(self.botoes)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selecionado = (self.selecionado + 1) % len(self.botoes)
            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                return self.botoes[self.selecionado][0]

        return None

    def draw_botoes(self, tela):
        for i, (_, botao) in enumerate(self.botoes):
            botao.draw(tela, destacado=(i == self.selecionado))


class TelaMenu(TelaBotoes):
    """Tela inicial. Ações: 'iniciar' e 'sair'."""

    def __init__(self):
        super().__init__(
            [("iniciar", "INICIAR JOGO"), ("sair", "SAIR")],
            y_inicial=350,
        )
        self.fonte_titulo = pygame.font.Font(FONTE, 44)
        self.fonte_dica = pygame.font.Font(FONTE, 16)

        imagem = pygame.image.load("assets/images/tela_menu_principal.jpg").convert()
        self.fundo = pygame.transform.scale(imagem, (LARGURA, ALTURA))

    def draw(self, tela):
        tela.blit(self.fundo, (0, 0))

        # Título quebrado em duas linhas pra caber na tela
        linhas = ["Sabrina Doesn't Know", "How To Integrate"]
        espessura = 3  # grossura do contorno em pixels

        for i, linha in enumerate(linhas):
            centro = (LARGURA // 2, 120 + i * 55)

            # Desenha o contorno preto ao redor
            contorno = self.fonte_titulo.render(linha, True, PRETO)
            for dx in range(-espessura, espessura + 1):
                for dy in range(-espessura, espessura + 1):
                    if dx != 0 or dy != 0:
                        pos_contorno = contorno.get_rect(center=(centro[0] + dx, centro[1] + dy))
                        tela.blit(contorno, pos_contorno)

            # Desenha o texto dourado por cima
            texto = self.fonte_titulo.render(linha, True, DOURADO)
            tela.blit(texto, texto.get_rect(center=centro))

        self.draw_botoes(tela)

        dica = self.fonte_dica.render("Use o mouse ou as setas + Enter", True, CINZA_CLARO)
        tela.blit(dica, dica.get_rect(center=(LARGURA // 2, ALTURA - 40)))


class TelaPausa(TelaBotoes):
    """Tela de pausa, desenhada por cima do jogo congelado.
    Ações: 'continuar', 'reiniciar' e 'menu'."""

    def __init__(self):
        super().__init__(
            [
                ("continuar", "CONTINUAR"),
                ("reiniciar", "REINICIAR"),
                ("menu", "MENU INICIAL"),
            ],
            y_inicial=250,
        )
        self.fonte_titulo = pygame.font.Font(FONTE, 56)
        self.fonte_dica = pygame.font.Font(FONTE, 16)

        # Película escura semitransparente (criada uma vez só)
        self.pelicula = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        self.pelicula.fill((0, 0, 0, 170))

    def draw(self, tela):
        # Obs.: o jogo já deve ter sido desenhado antes de chamar isto
        tela.blit(self.pelicula, (0, 0))

        titulo = self.fonte_titulo.render("PAUSADO", True, DOURADO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 140)))

        self.draw_botoes(tela)

        dica = self.fonte_dica.render("ESC ou P para continuar", True, BRANCO)
        tela.blit(dica, dica.get_rect(center=(LARGURA // 2, ALTURA - 40)))


class TelaFim(TelaBotoes):
    """Base das telas de fim de jogo (derrota e vitória): imagem de fundo
    em tela cheia e dois botões lado a lado na faixa preta de baixo.
    Ações: 'reiniciar' e 'menu'."""

    def __init__(self, arquivo_imagem, texto_reiniciar, texto_menu):
        super().__init__(
            [("reiniciar", texto_reiniciar), ("menu", texto_menu)],
            y_inicial=0,
        )

        imagem = pygame.image.load(arquivo_imagem).convert()
        self.fundo = pygame.transform.scale(imagem, (LARGURA, ALTURA))

        # Reposiciona os botões lado a lado, dentro da faixa preta inferior da imagem
        largura, altura, folga = 340, 52, 30
        y_centro = ALTURA - 38
        for i, (_, botao) in enumerate(self.botoes):
            botao.rect = pygame.Rect(0, 0, largura, altura)
            deslocamento = (largura + folga) / 2 * (1 if i else -1)
            botao.rect.center = (int(LARGURA / 2 + deslocamento), y_centro)

    def handle_event(self, event):
        # Na navegação lateral, as setas esquerda/direita também trocam de botão
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a):
                self.selecionado = (self.selecionado - 1) % len(self.botoes)
                return None
            if event.key in (pygame.K_RIGHT, pygame.K_d):
                self.selecionado = (self.selecionado + 1) % len(self.botoes)
                return None
        return super().handle_event(event)

    def draw(self, tela):
        tela.blit(self.fundo, (0, 0))
        self.draw_botoes(tela)


class TelaGameOver(TelaFim):
    """Tela de derrota (quando a vida da Sabrina chega a 0)."""

    def __init__(self):
        super().__init__(
            "assets/images/tela_derrota.jpeg",
            "JOGAR NOVAMENTE",
            "MENU PRINCIPAL",
        )


class TelaVitoria(TelaFim):
    """Tela de vitória (quando o boss é derrotado)."""

    def __init__(self):
        super().__init__(
            "assets/images/tela_vitoria.jpeg",
            "JOGAR NOVAMENTE",
            "MENU PRINCIPAL",
        )