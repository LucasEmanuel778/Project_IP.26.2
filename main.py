import sys
import pygame

pygame.init()

from constants import (
    FONTE, LARGURA, ALTURA, FPS, TITULO,
    PRETO, BRANCO, CINZA,
    ESTADO_MENU, ESTADO_JOGANDO, ESTADO_PAUSADO,
    ESTADO_GAME_OVER
)

from src.entities.player import Player
from src.ui.telas import TelaMenu, TelaPausa, TelaGameOver
from src.managers.audio_manager import AudioManager
from src.managers.score_manager import ScoreManager
from src.managers.level_manager import LevelManager
from src.entities.inimigos import Inimigo
from src.entities.npcs import NPC

from src.entities.coletavel import (
    ColetavelPulo, ColetavelDano, ColetavelVelocidade,
    ColetavelPonto, ColetavelVida
)


class Game:
    def __init__(self):
        pygame.init()

        self.tela = pygame.display.set_mode((LARGURA, ALTURA), pygame.SCALED)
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

        # NPCs do cenário inicial
        self.npcs_iniciais = [
          NPC(int(LARGURA * 0.4) - 20, ALTURA - 84, "Daniel", [
                ("Daniel", "SABRINA??, é você mesmo?"),
                ("Sabrina", "How are you?"),
                ("Daniel", "Po Sabrina, em inglês tu me quebra kkkkk"),
                ("Sabrina", "Estou praticando meu inglês!")
            ])
        ]

        self.cenario_inicial = self.level_manager.cenario_atual

        self._sincronizar_cenario_atual()

    def _sincronizar_cenario_atual(self):
        """Sincroniza os objetos com o cenário atual."""

        cenario = self.level_manager.cenario_atual

        self.plataformas = cenario["plataformas"]
        self.coletaveis = cenario["coletaveis"]
        self.inimigos = cenario["inimigos"]
        self.boss = cenario["boss"]

        # NPCs aparecem apenas no cenário inicial
        if cenario is self.cenario_inicial:
            self.npcs = self.npcs_iniciais
        else:
            self.npcs = []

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
        self.audio.tocar_musica()

    def ir_para_menu(self):
        self.tela_menu.selecionado = 0
        self.estado = ESTADO_MENU
        self.audio.tocar_musica()

    def processar_eventos(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.rodando = False

            # F11 deixa o jogo em tela cheia
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                pygame.display.toggle_fullscreen()

            # Menu inicial
            if self.estado == ESTADO_MENU:
                acao = self.tela_menu.handle_event(event)

                if acao == "iniciar":
                    self.inicializar_objetos()
                    self.estado = ESTADO_JOGANDO

                elif acao == "sair":
                    self.rodando = False

                continue

            # Tela de pausa
            if self.estado == ESTADO_PAUSADO:
                acao = self.tela_pausa.handle_event(event)

                if acao == "continuar":
                    self.continuar_jogo()

                elif acao == "reiniciar":
                    self.reiniciar_jogo()

                elif acao == "menu":
                    self.ir_para_menu()
                    continue

            # Tela de Game Over
            if self.estado == ESTADO_GAME_OVER:
                acao = self.tela_game_over.handle_event(event)

                if acao == "reiniciar":
                    self.reiniciar_jogo()

                elif acao == "menu":
                    self.ir_para_menu()

                continue

            if event.type == pygame.KEYDOWN:

                # Interação com NPCs
                if event.key == pygame.K_e and self.estado == ESTADO_JOGANDO:
                    for npc in self.npcs:
                        npc.interagir()

                # Alterna pausa
                if event.key in (pygame.K_p, pygame.K_ESCAPE):

                    if self.estado == ESTADO_JOGANDO:
                        self.pausar_jogo()

                    elif self.estado == ESTADO_PAUSADO:
                        self.continuar_jogo()

    def atualizar(self, dt):

        if self.estado == ESTADO_JOGANDO:

            teclas = pygame.key.get_pressed()
            self.player.update(teclas, dt, self.plataformas)

            # Transição para o cenário da direita
            if self.player.rect.right >= LARGURA:

                if self.level_manager.avancar_direita():
                    self.player.rect.left = 5
                    self.player.pos_x = float(self.player.rect.centerx)
                    self._sincronizar_cenario_atual()

                else:
                    self.player.rect.right = LARGURA
                    self.player.pos_x = float(self.player.rect.centerx)

            # Transição para o cenário da esquerda
            elif self.player.rect.left <= 0:

                if self.level_manager.voltar_esquerda():
                    self.player.rect.right = LARGURA - 5
                    self.player.pos_x = float(self.player.rect.centerx)
                    self._sincronizar_cenario_atual()

                else:
                    self.player.rect.left = 0
                    self.player.pos_x = float(self.player.rect.centerx)

            # Atualização dos NPCs
            for npc in self.npcs:
                npc.update(self.player)

            # Sistema de coletáveis
            for item in self.coletaveis:

                if not item.coletado and self.player.rect.colliderect(item.rect):
                    self.score.adicionar(
                        item.aplicar_efeito(self.player)
                    )

            self.coletaveis = [
                item for item in self.coletaveis
                if not item.coletado
            ]

            self.level_manager.cenario_atual["coletaveis"] = self.coletaveis

            # Sistema de inimigos e combate
            for inimigo in self.inimigos:

                inimigo.update(dt, self.plataformas)

                # Player ataca inimigo
                if self.player.atacando and self.player.hitbox_atq:

                    if (
                        self.player.hitbox_atq.colliderect(inimigo.rect)
                        and inimigo not in self.player.alvos_atingidos
                    ):
                        inimigo.tomar_dano(self.player.dano_chicote)
                        self.player.alvos_atingidos.add(inimigo)

                # Inimigo encosta no player
                if self.player.rect.colliderect(inimigo.rect):
                    self.player.tomar_dano(20)

            inimigos_vivos = []
            for inimigo in self.inimigos:
                if inimigo.hp > 0:
                    inimigos_vivos.append(inimigo)
                else:
                    self.score.adicionar(100)

            self.inimigos = inimigos_vivos

            self.level_manager.cenario_atual["inimigos"] = self.inimigos
                        # Sistema de combate do Boss
            if self.boss is not None and self.boss.hp > 0:

                # Atualiza o efeito visual de dano
                self.boss.update(dt, self.player, self.plataformas)

                # Player ataca o Boss
                if self.player.atacando and self.player.hitbox_atq:

                    if (self.player.hitbox_atq.colliderect(self.boss.rect) and self.boss not in self.player.alvos_atingidos):
                        self.boss.tomar_dano(self.player.dano_chicote)
                        self.player.alvos_atingidos.add(self.boss)

                        print("Vida do Boss:", self.boss.hp)

                # Boss causa dano por contato
                if self.boss.hp > 0:
                    if self.player.rect.colliderect(self.boss.rect):
                        self.player.tomar_dano(self.boss.dano)

            # Game Over
            if self.player.vida <= 0:
                self.tela_game_over.selecionado = 0
                self.estado = ESTADO_GAME_OVER

    def desenhar(self):

        self.tela.fill(PRETO)

        if self.estado == ESTADO_MENU:
            self.tela_menu.draw(self.tela)

        elif self.estado in (ESTADO_JOGANDO, ESTADO_PAUSADO):

            # Fundo do cenário
            self.tela.blit(
                self.level_manager.cenario_atual["fundo"],
                (0, 0)
            )

            # Player
            self.player.draw(self.tela)

            # Plataformas
            for plat in self.plataformas:
                pygame.draw.rect(self.tela, CINZA, plat)

            # Coletáveis
            for item in self.coletaveis:
                item.draw(self.tela)

            # Inimigos
            for inimigo in self.inimigos:
                inimigo.draw(self.tela)

            # Boss   
            if self.boss is not None and self.boss.hp > 0:
                self.boss.draw(self.tela)
            # NPCs
            for npc in self.npcs:
                npc.draw(self.tela)

            # Diálogos dos NPCs
            em_dialogo = any(npc.conversando for npc in self.npcs)
            for npc in self.npcs:
                npc.desenhar_dialogo(self.tela)

            # HUD (pontos e barra de vida) - só aparece fora de diálogos
            if not em_dialogo:
                self.score.draw(self.tela, self.player.vida, self.player.vida_maxima)

            if self.boss is not None and self.boss.hp > 0:
                self.boss.desenhar_barra_vida(self.tela)
            
            # Tela de pausa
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