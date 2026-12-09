import sys
import pygame

pygame.init()  # também inicia o mixer (os coletáveis carregam sons ao serem importados)


from constants import (
    FONTE, LARGURA, ALTURA, FPS, TITULO,
    PRETO, BRANCO, CINZA, 
    ESTADO_MENU, ESTADO_JOGANDO, ESTADO_PAUSADO, ESTADO_GAME_OVER
)
from src.entities.player import Player
from src.ui.telas import TelaMenu, TelaPausa, TelaGameOver
from src.managers.audio_manager import AudioManager
from src.managers.score_manager import ScoreManager
from src.managers.level_manager import LevelManager
from src.entities.inimigos import Inimigo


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
        self.fonte_debug = pygame.font.Font(FONTE, 20)

        self.rodando = True
        self.estado = ESTADO_MENU
        self.tela_menu = TelaMenu()
        self.tela_pausa = TelaPausa()
        self.tela_game_over = TelaGameOver()
        self.audio = AudioManager()
        self.audio.tocar_musica()
        self.score = ScoreManager()

        self.level_manager = LevelManager()
        self.inicializar_objetos()

    def inicializar_objetos(self):
        """Instancia ou reseta os objetos da partida."""
        self.level_manager.resetar_todos()
        self.score.resetar()
        self.player = Player(120, ALTURA - 60)
        self._sincronizar_cenario_atual()

    def _sincronizar_cenario_atual(self):
        """Aponta as listas do Game para o cenário em que o player está agora."""
        cenario = self.level_manager.cenario_atual
        self.plataformas = cenario["plataformas"]
        self.coletaveis = cenario["coletaveis"]
        self.inimigos = cenario["inimigos"]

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

            # --- ADICIONE ESTAS LINHAS (Transição pelas bordas) ---
            if self.player.rect.right >= LARGURA:
                if self.level_manager.avancar_direita():
                    self.player.rect.left = 5
                    self.player.pos_x = float(self.player.rect.centerx)
                    self._sincronizar_cenario_atual()
                else:
                    self.player.rect.right = LARGURA
                    self.player.pos_x = float(self.player.rect.centerx)

            elif self.player.rect.left <= 0:
                if self.level_manager.voltar_esquerda():
                    self.player.rect.right = LARGURA - 5
                    self.player.pos_x = float(self.player.rect.centerx)
                    self._sincronizar_cenario_atual()
                else:
                    self.player.rect.left = 0
                    self.player.pos_x = float(self.player.rect.centerx)
            # ------------------------------------------------------

            for item in self.coletaveis:
                if not item.coletado and self.player.rect.colliderect(item.rect):
                    self.score.adicionar(item.aplicar_efeito(self.player))

            self.coletaveis = [item for item in self.coletaveis if not item.coletado]
            self.level_manager.cenario_atual["coletaveis"] = self.coletaveis  # <-- ADICIONE ESTA LINHA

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

            self.inimigos = [inimigo for inimigo in self.inimigos if inimigo.hp > 0]
            self.level_manager.cenario_atual["inimigos"] = self.inimigos  # <-- ADICIONE ESTA LINHA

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
            self.tela.blit(self.level_manager.cenario_atual["fundo"], (0, 0))
            self.player.draw(self.tela)
            for plat in self.plataformas:
                pygame.draw.rect(self.tela, CINZA, plat)

            for item in self.coletaveis:
                item.draw(self.tela)

            for inimigo in self.inimigos:
                inimigo.draw(self.tela)

            # HUD por cima do jogo (e por baixo da tela de pausa)
            self.score.draw(self.tela, self.player.vida)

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
