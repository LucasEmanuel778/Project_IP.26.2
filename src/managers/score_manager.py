import pygame
from constants import BRANCO, DOURADO, FONTE, VERMELHO


class ScoreManager:
    """Guarda a pontuação da partida e desenha o HUD (pontos e vida)."""

    def __init__(self):
        self.fonte = pygame.font.Font(FONTE, 24)
        self.pontos = 0

    def resetar(self):
        self.pontos = 0

    def adicionar(self, valor):
        self.pontos += valor

    def draw(self, tela, vida):
        texto_pontos = self.fonte.render(f"Pontos: {self.pontos}", True, DOURADO)
        texto_vida = self.fonte.render(f"Vida: {max(0, vida)}", True, VERMELHO)
        tela.blit(texto_pontos, (15, 10))
        tela.blit(texto_vida, (15, 40))