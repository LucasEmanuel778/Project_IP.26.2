import sys
import pygame

pygame.init()  # também inicia o mixer (os coletáveis carregam sons ao serem importados)

from constants import (
    LARGURA, ALTURA, FPS, TITULO,
    PRETO, BRANCO, CINZA, 
    ESTADO_MENU, ESTADO_JOGANDO, ESTADO_PAUSADO, ESTADO_GAME_OVER
)
from src.entities.player import Player
from src.ui.telas import TelaMenu, TelaPausa, TelaGameOver
from src.managers.audio_manager import AudioManager
from src.entities.inimigos import Inimigo
from src.entities.npcs import NPC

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
        self.tela_game_over = TelaGameOver()
        self.audio = AudioManager()
        self.audio.tocar_musica()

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
        self.inimigos = [
            Inimigo(self.plataformas[0].centerx, self.plataformas[0].top - 30),  # Nasce no meio da plataforma 1
            Inimigo(self.plataformas[1].centerx, self.plataformas[1].top - 30),  # Nasce no meio da plataforma 2
            Inimigo(50, ALTURA - 40)  # Nasce no chão à esquerda
        ]
        self.npcs = [
            NPC(600, ALTURA - 40, "Daniel",[
                ("Daniel", "SABRINA??, é você mesmo?"),
                ("Sabrina", "How are you?"),
                ("Daniel", "Po Sabrina, em inglês tu me quebra kkkkk"),
                ("Sabrina", "Now he's thinkin' 'bout me every night, oh")
            ])
        ]
        pass

    def pausar_jogo(self):
        self.tela_pausa.selecionado = 0
        self.estado = ESTADO_PAUSADO
        self.audio.pausar_musica()

    def continuar_jogo(self):
        self.estado = ESTADO_JOGANDO
        self.audio.retomar_musica()

    def reiniciar_jogo(self):
        self.inicializar_objetos()
        self.estado = ESTADO_JOGANDO
        self.audio.tocar_musica()  # recomeça a música do início

    def ir_para_menu(self):
        self.tela_menu.selecionado = 0
        self.estado = ESTADO_MENU
        self.audio.tocar_musica()  # menu toca a música desde o início, como ao abrir o jogo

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
                    self.continuar_jogo()
                elif acao == "reiniciar":
                    self.reiniciar_jogo()
                elif acao == "menu":
                    self.ir_para_menu()
                    continue

            if self.estado == ESTADO_GAME_OVER:
                acao = self.tela_game_over.handle_event(event)
                if acao == "reiniciar":
                    self.reiniciar_jogo()

                elif acao == "menu":
                    self.ir_para_menu()
                continue

            if event.type == pygame.KEYDOWN:
                # Chama a função (interagir) dos npcs quando pressiona a tecla "E"
                if event.key == pygame.K_e and self.estado == ESTADO_JOGANDO:
                    for npc in self.npcs:
                        npc.interagir()
                
                # Alterna Pausa
                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    if self.estado == ESTADO_JOGANDO:
                        self.pausar_jogo()
                    elif self.estado == ESTADO_PAUSADO:
                        self.continuar_jogo()

                # Reinicia no Game Over
                elif event.key == pygame.K_r and self.estado == ESTADO_GAME_OVER:
                    self.reiniciar_jogo()

    def atualizar(self, dt):
        if self.estado == ESTADO_JOGANDO:
            teclas = pygame.key.get_pressed()
            self.player.update(teclas, dt, self.plataformas)

            for npc in self.npcs:
                npc.update(self.player)
            for item in self.coletaveis:
                if not item.coletado and self.player.rect.colliderect(item.rect):
                    self.pontuacao += item.aplicar_efeito(self.player)

            self.coletaveis = [item for item in self.coletaveis if not item.coletado]
            for inimigo in self.inimigos:
                inimigo.update(dt, self.plataformas)
                # sistema de colisão entre player e inimigos
                # 1. Player ataca Inimigo
                if self.player.atacando and self.player.hitbox_atq:
                    if self.player.hitbox_atq.colliderect(inimigo.rect) and inimigo not in self.player.alvos_atingidos:
                        inimigo.tomar_dano(self.player.dano_chicote)
                        self.player.alvos_atingidos.add(inimigo)

                # 2. Inimigo encosta no Player
                if self.player.rect.colliderect(inimigo.rect):
                    self.player.tomar_dano(20)

            # Remove inimigos que zeraram o HP (igual vocês já fazem com self.coletaveis)
            self.inimigos = [inimigo for inimigo in self.inimigos if inimigo.hp > 0]

            # Se a vida do Player acabar, vai para Game Over
            if self.player.vida <= 0:
                self.tela_game_over.selecionado = 0
                self.estado = ESTADO_GAME_OVER
                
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

            for inimigo in self.inimigos:
                inimigo.draw(self.tela)

            for npc in self.npcs:
                npc.draw(self.tela)

            for npc in self.npcs:
                if npc.conversando:
                    npc.desenhar_dialogo(self.tela)

            if self.estado == ESTADO_PAUSADO:
                self.tela_pausa.draw(self.tela)

        elif self.estado == ESTADO_GAME_OVER:
            self.tela_game_over.draw(self.tela)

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