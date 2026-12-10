import pygame
from constants import BRANCO, DOURADO, FONTE, VERMELHO, CINZA_ESCURO


class ScoreManager:
    """Guarda a pontuação da partida e desenha o HUD (pontos e barra de vida)."""

    BARRA_X, BARRA_Y = 15, 10
    BARRA_LARGURA, BARRA_ALTURA = 220, 22
    ICONE_TAMANHO = 24  # maior lado do ícone de cada coletável no HUD

    def __init__(self):
        self.fonte = pygame.font.Font(FONTE, 24)
        self.fonte_barra = pygame.font.Font(FONTE, 14)
        self.pontos = 0
        self.coletados = {}  # classe do coletável -> (ícone, quantidade)

    def resetar(self):
        self.pontos = 0
        self.coletados = {}

    def registrar_coletavel(self, item):
        """Conta mais um coletável do mesmo tipo que `item`."""
        tipo = type(item)
        icone, qtd = self.coletados.get(tipo, (self._criar_icone(item), 0))
        self.coletados[tipo] = (icone, qtd + 1)

    def _criar_icone(self, item):
        """Imagem do coletável reduzida para o HUD (ou um quadrado colorido, se ele não tiver imagem)."""
        if item.imagem:
            largura, altura = item.imagem.get_size()
            escala = self.ICONE_TAMANHO / max(largura, altura)
            novo_tamanho = (max(1, round(largura * escala)), max(1, round(altura * escala)))
            return pygame.transform.smoothscale(item.imagem, novo_tamanho)
        quadrado = pygame.Surface((self.ICONE_TAMANHO, self.ICONE_TAMANHO))
        quadrado.fill(item.cor)
        return quadrado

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
        # a imagem de cada item + a quantidade pega, só dos tipos já coletados
        x = 15
        for icone, qtd in self.coletados.values():
            pos = icone.get_rect(midleft=(x, y + self.ICONE_TAMANHO // 2))
            tela.blit(icone, pos)
            texto = self.fonte_barra.render(f"x{qtd}", True, BRANCO)
            tela.blit(texto, texto.get_rect(midleft=(pos.right + 5, pos.centery)))
            x = pos.right + 5 + texto.get_width() + 14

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