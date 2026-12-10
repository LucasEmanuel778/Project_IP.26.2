import pygame
from constants import (ALTURA, LARGURA)

TIPOS = ("limite", "derivada", "integral")
PASTA_SPRITES = "assets/images"

ESPELHAR_AO_VIRAR = {
    "limite": False,
    "derivada": False,
    "integral": False,
}

_cache_sprites = {}  # lê cada arquivo só uma vez


def carregar_sprites(tipo, tamanho=(40, 40)):
    chave = (tipo, tamanho)
    if chave not in _cache_sprites:
        img = pygame.image.load(f"{PASTA_SPRITES}/{tipo}.png")
        if pygame.display.get_surface() is not None:
            img = img.convert_alpha()
        img = pygame.transform.scale(img, tamanho)
        flash = pygame.mask.from_surface(img).to_surface(
            setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0)
        )
        _cache_sprites[chave] = {
            (False, False): img,
            (False, True): pygame.transform.flip(img, True, False),
            (True, False): flash,
            (True, True): pygame.transform.flip(flash, True, False),
        }
    return _cache_sprites[chave]


class ProjetilInimigo:
    def __init__(self, x, y, direcao):
        self.rect = pygame.Rect(0, 0, 14, 14)
        self.rect.center = (x, y)
        self.pos_x = float(self.rect.x)
        self.direcao = direcao
        self.velocidade = 320
        self.dano = 15
        self.ativo = True

    def update(self, dt, plataformas, player):
        self.pos_x += self.velocidade * self.direcao * dt
        self.rect.x = round(self.pos_x)

        if self.rect.right < 0 or self.rect.left > LARGURA:
            self.ativo = False
            return

        for plat in plataformas:
            if self.rect.colliderect(plat):
                self.ativo = False
                return

        if player is not None and self.rect.colliderect(player.rect):
            player.tomar_dano(self.dano)
            self.ativo = False

    def draw(self, tela):
        pygame.draw.circle(tela, (160, 32, 240), self.rect.center, 7)
        pygame.draw.circle(tela, (255, 220, 255), self.rect.center, 3)


class Inimigo:
    def __init__(self, x, y, tipo="limite"):
        if tipo not in TIPOS:
            raise ValueError(f"Tipo de inimigo inválido: {tipo!r}. Use um destes: {TIPOS}")
        self.tipo = tipo

        # Valores padrão (caso venha algum tipo genérico)
        tamanho = (40, 40)
        self.velocidade = 200
        self.hp = 30
        self.duracao_stun = 0.1

        # Configuração específica de cada um dos 3 inimigos
        if self.tipo == "derivada":      # 1. RÁPIDO
            tamanho = (38, 38)
            self.velocidade = 250
            self.hp = 20
            self.duracao_stun = 0.05

        elif self.tipo == "integral":    # 2. TANK
            tamanho = (60, 60)
            self.velocidade = 95
            self.hp = 80
            self.duracao_stun = 0.0      # Não trava ao levar dano

        elif self.tipo == "limite":      # 3. ATIRADOR
            tamanho = (42, 42)
            self.velocidade = 110
            self.hp = 30

        self.sprites = carregar_sprites(tipo, tamanho)

        # Ajusta o Y para o Tank (60px) não nascer afundado no chão se foi passado y para 40px
        ajuste_y = tamanho[1] - 40
        self.rect = pygame.Rect(x, y - ajuste_y, tamanho[0], tamanho[1])
        self.pos_x = float(self.rect.x)

        self.direcao = 1
        self.vel_y = 0
        self.gravidade = 1200
        self.plataforma_atual = None
        self.tempo_flash = 0
        self.tempo_stun = 0

        # Controle de tiro (usado pelo "limite")
        self.projeteis = []
        self.cooldown_tiro = 2.4
        self.timer_tiro = 1.2

    def tomar_dano(self, dano):
        self.hp -= dano
        self.tempo_flash = 0.15
        self.tempo_stun = self.duracao_stun

    def update(self, dt, plataformas, player=None):
        if self.tempo_stun <= 0:
            self.pos_x += self.velocidade * self.direcao * dt
            self.rect.x = round(self.pos_x)

        self.vel_y += self.gravidade * dt
        self.rect.y += self.vel_y * dt
        self.plataforma_atual = None

        if self.tempo_flash > 0:
            self.tempo_flash -= dt

        if self.tempo_stun > 0:
            self.tempo_stun -= dt

        for plat in plataformas:
            if self.rect.colliderect(plat) and self.vel_y >= 0:
                self.rect.bottom = plat.top
                self.vel_y = 0
                self.plataforma_atual = plat

        if self.plataforma_atual is not None:
            if self.rect.right >= self.plataforma_atual.right:
                self.rect.right = self.plataforma_atual.right
                self.pos_x = float(self.rect.x)
                self.direcao = -1
            elif self.rect.left <= self.plataforma_atual.left:
                self.rect.left = self.plataforma_atual.left
                self.pos_x = float(self.rect.x)
                self.direcao = 1
        else:
            if self.rect.right >= LARGURA:
                self.rect.right = LARGURA
                self.pos_x = float(self.rect.x)
                self.direcao = -1
            elif self.rect.left <= 0:
                self.rect.left = 0
                self.pos_x = float(self.rect.x)
                self.direcao = 1

        if self.rect.bottom >= ALTURA:
            self.rect.bottom = ALTURA
            self.vel_y = 0

        # Lógica exclusiva do inimigo atirador ("limite")
        if self.tipo == "limite":
            if player is not None:
                dist_x = player.rect.centerx - self.rect.centerx
                dist_y = abs(player.rect.centery - self.rect.centery)

                # Mira e atira se a Sabrina estiver a até 450px e na mesma altura
                if abs(dist_x) <= 450 and dist_y <= 90:
                    self.direcao = 1 if dist_x >= 0 else -1
                    self.timer_tiro -= dt
                    if self.timer_tiro <= 0:
                        saida_x = self.rect.right if self.direcao == 1 else self.rect.left
                        self.projeteis.append(ProjetilInimigo(saida_x, self.rect.centery, self.direcao))
                        self.timer_tiro = self.cooldown_tiro

            for proj in self.projeteis:
                proj.update(dt, plataformas, player)
            self.projeteis = [p for p in self.projeteis if p.ativo]

    def draw(self, tela):
        espelhar = ESPELHAR_AO_VIRAR[self.tipo] and self.direcao == -1
        img = self.sprites[(self.tempo_flash > 0, espelhar)]
        tela.blit(img, img.get_rect(midbottom=self.rect.midbottom))

        for proj in self.projeteis:
            proj.draw(tela)