import pygame
from constants import BRANCO, DOURADO, FONTE, VERMELHO, CINZA_ESCURO


class ScoreManager:
    """Guarda a pontuação da partida e desenha o HUD (pontos e barra de vida)."""

    BARRA_X, BARRA_Y = 15, 10
    BARRA_LARGURA, BARRA_ALTURA = 220, 22

    def __init__(self):
        self.fonte = pygame.font.Font(FONTE, 24)
        self.fonte_barra = pygame.font.Font(FONTE, 14)
        self.pontos = 0
        self.coletados = {}  # classe do coletável -> (cor, quantidade)

    def resetar(self):
        self.pontos = 0
        self.coletados = {}

    def registrar_coletavel(self, item):
        """Conta mais um coletável do mesmo tipo que `item`."""
        tipo = type(item)
        _, qtd = self.coletados.get(tipo, (item.cor, 0))
        self.coletados[tipo] = (item.cor, qtd + 1)

    def adicionar(self, valor):
        self.pontos += valor

    def draw(self, tela, vida, vida_maxima=100):
        texto_pontos = self.fonte.render(f"Pontos: {self.pontos}", True, DOURADO)
        self._desenhar_barra_vida(tela, vida, vida_maxima)
        # pontos ficam logo abaixo da barra de vida
        y_pontos = self.BARRA_Y + self.BARRA_ALTURA + 8
        tela.blit(texto_pontos, (15, y_pontos))
        self._desenhar_coletados(tela, y_pontos + texto_pontos.get_height() + 6)

    def _desenhar_coletados(self, tela, y):
        # um quadradinho da cor do item + a quantidade pega, só dos tipos já coletados
        x = 15
        for cor, qtd in self.coletados.values():
            icone = pygame.Rect(x, y, 16, 16)
            pygame.draw.rect(tela, cor, icone)
            pygame.draw.rect(tela, BRANCO, icone, width=1)
            texto = self.fonte_barra.render(f"x{qtd}", True, BRANCO)
            tela.blit(texto, (icone.right + 5, y))
            x = icone.right + 5 + texto.get_width() + 14

    def _desenhar_barra_vida(self, tela, vida, vida_maxima):
        # garante que a vida fique entre 0 e o máximo
        vida = max(0, min(vida, vida_maxima))
        proporcao = vida / vida_maxima if vida_maxima > 0 else 0

        fundo = pygame.Rect(self.BARRA_X, self.BARRA_Y, self.BARRA_LARGURA, self.BARRA_ALTURA)
        preenchido = fundo.copy()
        preenchido.width = int(self.BARRA_LARGURA * proporcao)

        pygame.draw.rect(tela, CINZA_ESCURO, fundo)          # parte vazia (0)
        if preenchido.width > 0:
            pygame.draw.rect(tela, VERMELHO, preenchido)     # parte cheia
        pygame.draw.rect(tela, BRANCO, fundo, width=2)       # borda

        texto = self.fonte_barra.render(f"{vida}/{vida_maxima}", True, BRANCO)
        tela.blit(texto, texto.get_rect(center=fundo.center))