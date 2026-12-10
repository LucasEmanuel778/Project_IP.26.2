
import pygame
from constants import ALTURA, FONTE

class NPC:
    def __init__(self, x, y, nome, fala):
        self.largura = 40
        self.altura = 84
        self.velocidade_animacao = 333
        self.nome = nome
        self.fala = fala
        self.indice_fala = 0
        self.rect = pygame.Rect(x, y, 40, 40)
        self.rect.bottom = ALTURA
        self.cor = (150, 50, 200)
        self.proximo = False
        self.conversando = False
        self.area_interacao = self.rect.inflate(100, 80)
        self.fonte = pygame.font.Font(FONTE, 18)
        self.frames = []

        for i in range(4):
            imagem = pygame.image.load(
                f"assets/npc/idle_{i}.png"
            ).convert_alpha()

            imagem = imagem.subsurface(
                imagem.get_bounding_rect()
            ).copy()

            imagem = pygame.transform.scale(
                imagem, (self.largura, self.altura)
            )

            self.frames.append(imagem)

        self.frame_atual = 0
        self.ultimo_frame = pygame.time.get_ticks()
        self.velocidade_animacao = 500

    def update(self, player):
        self.proximo = self.area_interacao.colliderect(player.rect)

        # Atualiza a animação
        agora = pygame.time.get_ticks()

        if agora - self.ultimo_frame >= self.velocidade_animacao:
            self.frame_atual += 1

            if self.frame_atual >= len(self.frames):
                self.frame_atual = 0

            self.ultimo_frame = agora

        # Encerra a conversa ao se afastar
        if not self.proximo:
            self.conversando = False
            self.indice_fala = 0

    def interagir(self):
        if self.proximo:
            if not self.conversando:
                self.conversando = True
                self.indice_fala = 0
            else:
                self.indice_fala += 1

                # Encerra após a última fala
                if self.indice_fala >= len(self.fala):
                    self.conversando = False
                    self.indice_fala = 0

    def draw(self, tela):
        imagem = self.frames[self.frame_atual]

        imagem = pygame.transform.flip(imagem, True, False)

        posicao = imagem.get_rect(
            midbottom=self.rect.midbottom
        )

        tela.blit(imagem, posicao)

        if self.proximo and not self.conversando:
            texto = self.fonte.render(
                "[E] Conversar", True, (255, 255, 255)
            )

            tela.blit(texto, (self.rect.x - 30, posicao.y - 25))
    def desenhar_dialogo(self, tela):

        # Não desenha se não estiver conversando
        if not self.conversando:
            return

        largura = tela.get_width()
        altura = tela.get_height()
        
        caixa = pygame.Rect(20, int(altura * 0.15), largura - 40, 100)
        
        pygame.draw.rect(tela, (25, 25, 35), caixa)
        pygame.draw.rect(tela, (200, 170, 100), caixa, 2)

        personagem, mensagem = self.fala[self.indice_fala]

        nome = self.fonte.render(
            personagem, True, (200, 170, 100)
        )

        texto = self.fonte.render(
            mensagem, True, (255, 255, 255)
        )

        tela.blit(nome, (caixa.x + 15, caixa.y + 10))
        tela.blit(texto, (caixa.x + 15, caixa.y + 40))
