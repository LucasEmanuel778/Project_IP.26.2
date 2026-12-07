import pygame

class NPC:
    def __init__(self, x, y, nome, fala):
        self.nome = nome
        self.fala = fala
        self.indice_fala = 0
        self.rect = pygame.Rect(x, y , 40, 40)
        self.cor = (150,50,200)
        self.proximo = False
        self.conversando = False
        self.area_interacao = self.rect.inflate(100, 80)
        self.fonte = pygame.font.SysFont("arial", 18)


    def update(self, player):
        self.proximo = self.area_interacao.colliderect(player.rect)    

        if not self.proximo:
            self.conversando = False

    def interagir(self):
        if self.proximo:
            if not self.conversando:
                self.conversando = True
                self.indice_fala = 0
            else:
                self.indice_fala += 1

                if self.indice_fala >= len(self.fala):
                    self.conversando = False
                    self.indice_fala = 0

    def draw(self, tela):
        pygame.draw.rect(tela, self.cor, self.rect)

        if self.proximo and not self.conversando:
            texto = self.fonte.render(
                "[E] Conversar", True, (255, 255, 255)
            )

            tela.blit(texto, (self.rect.x - 30, self.rect.y - 25))

    def desenhar_dialogo(self, tela):
        largura = tela.get_width()

        caixa = pygame.Rect(20, 20, largura - 40, 100)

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