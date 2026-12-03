import pygame
from constants import (
    LARGURA, ALTURA, TITULO,
    PRETO, BRANCO, CINZA, CINZA_CLARO, CINZA_ESCURO, DOURADO
)


class Botao:
    """Botão retangular com efeito de hover e clique."""

    def __init__(self, texto, centro_x, centro_y, largura=280, altura=60):
        self.texto = texto
        self.rect = pygame.Rect(0, 0, largura, altura)
        self.rect.center = (centro_x, centro_y)
        self.fonte = pygame.font.SysFont("arial", 28, bold=True)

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


class TelaMenu:
    """Tela inicial. handle_event() devolve 'iniciar' ou 'sair' quando o jogador escolhe algo."""

    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("arial", 44, bold=True)
        self.fonte_dica = pygame.font.SysFont("arial", 16)

        cx = LARGURA // 2
        self.botoes = [
            ("iniciar", Botao("INICIAR JOGO", cx, 350)),
            ("sair", Botao("SAIR", cx, 430)),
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

    def draw(self, tela):
        tela.fill(PRETO)

        # Título quebrado em duas linhas pra caber na tela
        linhas = ["Sabrina Doesn't Know", "How To Integrate"]
        for i, linha in enumerate(linhas):
            texto = self.fonte_titulo.render(linha, True, DOURADO)
            tela.blit(texto, texto.get_rect(center=(LARGURA // 2, 120 + i * 55)))

        for i, (_, botao) in enumerate(self.botoes):
            botao.draw(tela, destacado=(i == self.selecionado))

        dica = self.fonte_dica.render(
            "Use o mouse ou as setas + Enter", True, CINZA_CLARO
        )
        tela.blit(dica, dica.get_rect(center=(LARGURA // 2, ALTURA - 40)))