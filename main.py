import sys
import pygame

pygame.init()
pygame.mixer.init()

pygame.mixer.music.load("assets/sounds/musica_fundo.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.05)

from constants import (
    LARGURA, ALTURA, FPS, TITULO,
    PRETO, BRANCO, CINZA, 
    ESTADO_MENU, ESTADO_JOGANDO, ESTADO_PAUSADO, ESTADO_GAME_OVER
)
from src.entities.player import Player
from src.ui.telas import TelaMenu, TelaPausa

from src.entities.coletavel import (
    ColetavelPulo, ColetavelDano, ColetavelVelocidade,
    ColetavelPonto, ColetavelVida
)

class Game:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO)
        self.clock = pygame.time.Clock()
        self.fonte_debug = pygame.font.SysFont("arial", 20)

        self.rodando = True
        self.estado = ESTADO_MENU
        self.tela_menu = TelaMenu()
        self.tela_pausa = TelaPausa()

        self.inicializar_objetos()

    def inicializar_objetos(self):
        """Instancia ou reseta os objetos da partida."""
        self.player = Player(LARGURA // 2, ALTURA // 2)
        self.plataformas = [ 
            pygame.Rect(250, 430, 300, 30), 
            pygame.Rect(90, 515, 140, 30)
        ]
        self.pontuacao = 0
        self.coletaveis = [
            ColetavelPulo(300, 410),        # Roxo (em cima da plataforma 1)
            ColetavelDano(500, 410),        # Laranja (em cima da plataforma 1)
            ColetavelVelocidade(160, 495),  # Azul (em cima da plataforma 2)
            ColetavelPonto(100, 580),       # Dourado (no chão à esquerda)
            ColetavelVida(700, 580),        # Verde (no chão à direita)
        ]
        pass

    def processar_eventos(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.rodando = False

            # Menu inicial: a própria tela decide o que fazer com o evento
            if self.estado == ESTADO_MENU:
                acao = self.tela_menu.handle_event(event)
                if acao == "iniciar":
                    self.inicializar_objetos()
                    self.estado = ESTADO_JOGANDO
                elif acao == "sair":
                    self.rodando = False
                continue

            # Tela de pausa: botões (ESC/P continuam funcionando logo abaixo)
            if self.estado == ESTADO_PAUSADO:
                acao = self.tela_pausa.handle_event(event)
                if acao == "continuar":
                    self.estado = ESTADO_JOGANDO
                elif acao == "reiniciar":
                    self.inicializar_objetos()
                    self.estado = ESTADO_JOGANDO
                elif acao == "menu":
                    self.tela_menu.selecionado = 0
                    self.estado = ESTADO_MENU
                    continue

            if event.type == pygame.KEYDOWN:
                # Alterna Pausa
                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    if self.estado == ESTADO_JOGANDO:
                        self.tela_pausa.selecionado = 0
                        self.estado = ESTADO_PAUSADO
                    elif self.estado == ESTADO_PAUSADO:
                        self.estado = ESTADO_JOGANDO

                # Reinicia no Game Over
                elif event.key == pygame.K_r and self.estado == ESTADO_GAME_OVER:
                    self.inicializar_objetos()
                    self.estado = ESTADO_JOGANDO

    def atualizar(self, dt):
        if self.estado == ESTADO_JOGANDO:
            teclas = pygame.key.get_pressed()
            self.player.update(teclas, dt, self.plataformas)
            for item in self.coletaveis:
                if not item.coletado and self.player.rect.colliderect(item.rect):
                    self.pontuacao += item.aplicar_efeito(self.player)

            self.coletaveis = [item for item in self.coletaveis if not item.coletado]
            pass

    def desenhar(self):
        self.tela.fill(PRETO)

        if self.estado == ESTADO_MENU:
            self.tela_menu.draw(self.tela)

        elif self.estado in (ESTADO_JOGANDO, ESTADO_PAUSADO):
            self.player.draw(self.tela)
            for plat in self.plataformas:
                pygame.draw.rect(self.tela, CINZA, plat)

            for item in self.coletaveis:
                item.draw(self.tela)

            if self.estado == ESTADO_PAUSADO:
                self.tela_pausa.draw(self.tela)

        pygame.display.flip()

    def run(self):
        while self.rodando:
            dt = self.clock.tick(FPS) / 1000.0
            self.processar_eventos()
            self.atualizar(dt)
            self.desenhar()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    jogo = Game()
    jogo.run()