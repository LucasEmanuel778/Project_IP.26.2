import pygame
from constants import (ALTURA, LARGURA)

TIPOS = ("limite", "derivada", "integral")  # cada tipo usa assets/images/<tipo>.png
PASTA_SPRITES = "assets/images"

# O desenho deve ser espelhado quando o inimigo anda para a esquerda? (o desenho original olha para a direita)
# Os três sprites atuais são símbolos sem rosto ("lim x→∞", "f dx" e o sinal de integral). Espelhar inverte as
# letras e a seta do "lim", por isso ficou False. Se você redesenhar com rosto, mude para True.
ESPELHAR_AO_VIRAR = {
    "limite": False,
    "derivada": False,
    "integral": False,
}

_cache_sprites = {}  # lê cada arquivo só uma vez


def carregar_sprites(tipo):
    """Devolve as 4 versões do sprite: normal/flash (branco de dano) e virado para cada lado."""
    if tipo not in _cache_sprites:
        img = pygame.image.load(f"{PASTA_SPRITES}/{tipo}.png")
        # convert_alpha só funciona depois que a janela foi criada; se ainda não foi, usa a imagem como está
        if pygame.display.get_surface() is not None:
            img = img.convert_alpha()
        # silhueta branca do desenho, usada no "flash" quando o inimigo toma dano
        flash = pygame.mask.from_surface(img).to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0))
        _cache_sprites[tipo] = {
            # chave = (está piscando?, está espelhado?)
            (False, False): img,
            (False, True): pygame.transform.flip(img, True, False),
            (True, False): flash,
            (True, True): pygame.transform.flip(flash, True, False),
        }
    return _cache_sprites[tipo]


class Inimigo:
    def __init__(self, x, y, tipo="limite"):
        if tipo not in TIPOS:
            raise ValueError(f"Tipo de inimigo inválido: {tipo!r}. Use um destes: {TIPOS}")
        self.tipo = tipo
        self.sprites = carregar_sprites(tipo)

        self.rect = pygame.Rect(x, y, 40, 40)
        self.velocidade = 200
        self.direcao = 1
        self.vel_y = 0
        self.gravidade = 1200
        self.hp = 30
        self.plataforma_atual = None  # Plataforma onde o inimigo está atualmente
        self.tempo_flash = 0
        self.tempo_stun = 0

    def tomar_dano(self, dano):
        self.hp -= dano
        self.tempo_flash = 0.15  # Tempo de flash em segundos
        self.tempo_stun = 0.1  # Tempo de stun em segundos

    def update(self, dt, plataformas):
        # verifica se o bicho n tomou stun, se ele tomou, ele para, se não, ele continua andando
        if self.tempo_stun <= 0:
            self.rect.x += self.velocidade * self.direcao * dt

        self.vel_y += self.gravidade * dt
        self.rect.y += self.vel_y * dt
        self.plataforma_atual = None  # Reseta para verificar neste frame

        if self.tempo_flash > 0:
            self.tempo_flash -= dt

        if self.tempo_stun > 0:
            self.tempo_stun -= dt

        # isso faz com que o inimigo mude de direção ao colidir com as plataformas ou com as bordas da tela, além de fazer eles não sairem da plataforma
        # verifica colisão com plataformas pra evitar que o inimigo pule da plataforma no inicio do game
        for plat in plataformas:
            if self.rect.colliderect(plat) and self.vel_y >= 0:
                self.rect.bottom = plat.top
                self.vel_y = 0
                self.plataforma_atual = plat  # Guarda a plataforma onde pisou

        if self.plataforma_atual is not None:
            if self.rect.right >= self.plataforma_atual.right:
                self.rect.right = self.plataforma_atual.right
                self.direcao = -1
            elif self.rect.left <= self.plataforma_atual.left:
                self.rect.left = self.plataforma_atual.left
                self.direcao = 1
        else:
            # Se estiver no chão principal, bate e volta nas bordas da tela
            if self.rect.right >= LARGURA:
                self.rect.right = LARGURA
                self.direcao = -1
            elif self.rect.left <= 0:
                self.rect.left = 0
                self.direcao = 1

        # Colisão com o chão (base da tela)
        if self.rect.bottom >= ALTURA:
            self.rect.bottom = ALTURA
            self.vel_y = 0

    def draw(self, tela):
        # espelha o desenho quando anda para a esquerda (só nos tipos marcados em ESPELHAR_AO_VIRAR)
        espelhar = ESPELHAR_AO_VIRAR[self.tipo] and self.direcao == -1
        img = self.sprites[(self.tempo_flash > 0, espelhar)]
        # alinha pelos pés: o sprite fica centrado na hitbox e com a base encostada nela
        tela.blit(img, img.get_rect(midbottom=self.rect.midbottom))