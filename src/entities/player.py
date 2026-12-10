import pygame
from constants import (LARGURA, ALTURA, BRANCO)

ESCALA = 1.5 # escala para aumentar o tamanho do player pq eu achei o sprite orginal pequeno

MARGEM_ATAQUE = 5

MOSTRAR_HITBOXES = False   # True = desenha a hitbox, retirei pra n ficar feio ne tropa

class Player:
    def __init__(self, x, y):
        ## status de posição, vida e tamanho do player
        self.pos_x = float(x)
        self.pos_y = float(y)
        self.rect = pygame.Rect(0, 0, 27 * ESCALA, 56 * ESCALA)   # sprite original é 27x56
        self.rect.center = (x, y)
        self.velocidade = 300
        self.velocidade_atual = self.velocidade
        self.vida_maxima = 100
        self.vida = self.vida_maxima
        self.forca_pulo = -550
        self.dano_chicote = 10
        self.vel_y = 0.0
        self.gravidade = 1200
        self.chao = False
        self.som_ataque = pygame.mixer.Sound('assets/sounds/som_ataque.wav')
        self.som_ataque.set_volume(0.5)
        self.som_chicote = pygame.mixer.Sound('assets/sounds/som_chicote1.wav')
        self.som_chicote.set_volume(0.4)
        self.som_dano = pygame.mixer.Sound("assets/sounds/som_dano.wav")
        self.som_dano.set_volume(0.5)
        self.som_pulo = pygame.mixer.Sound("assets/sounds/smw_jump.wav")
        self.som_pulo.set_volume(0.5)

        ## status de ataque do personagem pq quero fazer q nem o castlevania de 1986, essas floats são a duração de cada ação
        self.olhando_direita = True
        self.atacando = False
        self.duracao = 0.25
        self.tempo_atq = 0.0
        self.cooldown = 0.15
        self.cooldown_atual = 0.0
        self.alcance_chicote = 0  ## calculado mais abaixo, a partir do desenho do ataque
        self.altura_chicote = 16 * ESCALA
        self.hitbox_atq = None
        self.alvos_atingidos = set()
        self.tempo_invencivel = 0.0

        ## animação
        self.animacoes = {
            "parado": self.carregar_animacao("player", 4),
            "correndo": self.carregar_animacao("correndo", 4),
            "ataque": self.carregar_animacao("ataque", 1),
            "pulo": self.carregar_animacao("pulo", 1),
        }
        self.anim_atual = "parado"
        self.frame_atual = 0
        self.tempo_anim = 0.0
        self.fps_anims = {"parado": 3, "correndo": 10}  # quadros por segundo de cada animação (ataque e pulo têm 1 quadro só)

        # o alcance do golpe é medido no próprio desenho: até onde o microfone aparece à direita do corpo.
        # Assim, se você trocar o ataque1.png por outro desenho, a hitbox acompanha sozinha.
        desenho = self.animacoes["ataque"][0].get_bounding_rect(min_alpha=128)
        self.alcance_chicote = max(0, desenho.right - (int(MARGEM_ATAQUE * ESCALA) + self.rect.width))

    def carregar_animacao(self, prefixo, quantidade):
        """Carrega prefixo1.png até prefixoN.png da pasta assets."""
        frames = []
        for i in range(1, quantidade + 1):
            img = pygame.image.load(f"assets/images/{prefixo}{i}.png").convert_alpha()
            # scale (e não smoothscale) mantém a pixel art nítida, sem borrar
            img = pygame.transform.scale(img, (int(img.get_width() * ESCALA), int(img.get_height() * ESCALA)))
            frames.append(img)
        return frames

    def _definir_animacao(self, nome):
        """Troca a animação e reinicia o frame (evita IndexError quando as animações têm tamanhos diferentes)."""
        if nome != self.anim_atual:
            self.anim_atual = nome
            self.frame_atual = 0
            self.tempo_anim = 0.0

    def _atualizar_animacao(self, dt):
        frames = self.animacoes[self.anim_atual]
        if len(frames) == 1:
            return  # animação de um quadro só (ataque, pulo): não precisa avançar
        intervalo = 1 / self.fps_anims[self.anim_atual]
        self.tempo_anim += dt
        if self.tempo_anim >= intervalo:
            self.tempo_anim -= intervalo
            self.frame_atual = (self.frame_atual + 1) % len(frames)

    ## isso daqui atualiza a posição do personagem e capta o movimentos das teclas sem falar que aqui ele define o limie da tela e outros sistemas como gravidade
    def update(self, teclas, dt, plataformas=()):
        self._atualizar_timers_ataque(dt)

        dx = 0
        if teclas[pygame.K_a]:
            dx -= 1

        if teclas[pygame.K_d]:
            dx += 1

        if teclas[pygame.K_w] and self.chao:
            self.vel_y = self.forca_pulo
            self.chao = False
            self.som_pulo.play()

        ## vou colocar um easter egg de dobrar a velocidade enquando o player segura a setinha direita e se move
        self.velocidade_atual = self.velocidade * 2 if teclas[pygame.K_RIGHT] else self.velocidade

        ##  isso daqui evita que o player ataque em várias direções enquanto ataca
        if not self.atacando:
            if dx > 0:
                self.olhando_direita = True
            elif dx < 0:
                self.olhando_direita = False
        if (teclas[pygame.K_k] or teclas[pygame.K_SPACE]) and not self.atacando and self.cooldown_atual <= 0:
            self.iniciar_ataque()

        if self.tempo_invencivel > 0:
            self.tempo_invencivel -= dt

        ## vou colocar um sistema que o personagem pare quando for atacar que nem no castlevania de 1986, mas isso se limita para os movimentos na horizontal
        if self.atacando and self.chao:
            dx = 0

        ## escolhe a animação (precisa vir depois de todos os ajustes no dx)
        if self.atacando:
            self._definir_animacao("ataque")
        elif not self.chao:
            self._definir_animacao("pulo")  # no ar (pulando ou caindo)
        elif dx != 0:
            self._definir_animacao("correndo")
        else:
            self._definir_animacao("parado")
        self._atualizar_animacao(dt)

        ## aqui o eixo dy permanece em 0, pois usamos um sistema de gravidade pro pulo e o dy movia o personagem pelo plano usando o eixo y diretamente o que fazia a boneca "voar"
        ## sistema de colisao horizontal
        self.pos_x += dx * self.velocidade_atual * dt
        self.rect.centerx = round(self.pos_x)
        self.colisao_horizontal(dx, plataformas)

        ## sistema de colisão vertical
        self.chao = False
        self.vel_y += self.gravidade * dt
        self.pos_y += self.vel_y * dt
        self.rect.centery = round(self.pos_y)
        self.colisao_vertical(plataformas)

        self._atualizar_hitbox_ataque()

    def colisao_horizontal(self, dx, plataformas):
        for plat in plataformas:
            if self.rect.colliderect(plat):
                if dx > 0:
                    self.rect.right = plat.left
                elif dx < 0:
                    self.rect.left = plat.right
                self.pos_x = float(self.rect.centerx)

    def colisao_vertical(self, plataformas):
        for plat in plataformas:
            if self.rect.colliderect(plat):
                if self.vel_y > 0:
                    self.rect.bottom = plat.top
                    self.vel_y = 0
                    self.chao = True
                elif self.vel_y < 0:
                    self.rect.top = plat.bottom
                    self.vel_y = 0
                self.pos_y = float(self.rect.centery)

        if not self.chao and self.vel_y >= 0:
            sensor = self.rect.move(0, 1)
            for plat in plataformas:
                if sensor.colliderect(plat):
                    self.chao = True
                    self.vel_y = 0
                    break

        if self.rect.bottom >= ALTURA:
            self.rect.bottom = ALTURA
            self.pos_y = float(self.rect.centery)
            self.vel_y = 0
            self.chao = True

    def iniciar_ataque(self):
        self.atacando = True
        self.tempo_atq = self.duracao
        self.alvos_atingidos.clear()
        self.som_ataque.play()
        self.som_chicote.play()

    def _atualizar_timers_ataque(self, dt):
        if self.cooldown_atual > 0:
            self.cooldown_atual -= dt
        if self.atacando:
            self.tempo_atq -= dt
            if self.tempo_atq <= 0:
                self.atacando = False
                self.hitbox_atq = None
                self.cooldown_atual = self.cooldown

    def tomar_dano(self, dano):
        if self.tempo_invencivel <= 0:
            self.vida -= dano
            self.tempo_invencivel = 1.5  # 1.5 segundos invencível piscando
            self.som_dano.play()

    def _atualizar_hitbox_ataque(self):
        if not self.atacando:
            self.hitbox_atq = None
            return
        y_chicote = self.rect.centery - (self.altura_chicote // 2)
        if self.olhando_direita:
            x_chicote = self.rect.right

        else:
            x_chicote = self.rect.left - self.alcance_chicote
        self.hitbox_atq = pygame.Rect(x_chicote, y_chicote, self.alcance_chicote, self.altura_chicote)

    def draw(self, tela):
        # Alterna a visibilidade enquanto estiver invencível
        if self.tempo_invencivel <= 0 or int(self.tempo_invencivel * 15) % 2 == 0:
            img = self.animacoes[self.anim_atual][self.frame_atual]
            if not self.olhando_direita:
                img = pygame.transform.flip(img, True, False)

            if self.anim_atual == "ataque":
                # sprite largo: alinha o CORPO do desenho com a hitbox do player (pés na base dela).
                # Olhando para a direita o microfone sai pela direita; olhando para a esquerda, pela esquerda.
                margem = int(MARGEM_ATAQUE * ESCALA)
                if self.olhando_direita:
                    pos = img.get_rect(bottomleft=(self.rect.left - margem, self.rect.bottom))
                else:
                    pos = img.get_rect(bottomright=(self.rect.right + margem, self.rect.bottom))
            else:
                pos = img.get_rect(midbottom=self.rect.midbottom)
            tela.blit(img, pos)

        # contornos de teste (desligados por padrão: o sprite de ataque já mostra o alcance)
        if MOSTRAR_HITBOXES:
            pygame.draw.rect(tela, (0, 255, 0), self.rect, 1)
            if self.hitbox_atq is not None:
                pygame.draw.rect(tela, (255, 0, 0), self.hitbox_atq, 1)