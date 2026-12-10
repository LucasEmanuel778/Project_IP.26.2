import math
import random
import pygame

barulho_coletaveis = pygame.mixer.Sound('assets/sounds/smw_coin.wav')

PASTA_SPRITES = "assets/coletaveis"
# efeito de flutuar
AMPLITUDE_FLUTUAR = 3
VELOCIDADE_FLUTUAR = 3
_cache_sprites = {}  # lê os sprites só uma vez


def carregar_sprite(nome):
    """Carrega assets/coletaveis/<nome>.png (só na primeira vez) e reaproveita nas próximas."""
    if nome not in _cache_sprites:
        img = pygame.image.load(f"{PASTA_SPRITES}/{nome}.png")
        # convert_alpha só funciona depois que a janela foi criada; se ainda não foi, usa a imagem como está
        if pygame.display.get_surface() is not None:
            img = img.convert_alpha()
        _cache_sprites[nome] = img
    return _cache_sprites[nome]


class Coletavel:
    def __init__(self, x, y, cor, pontos=0, mensagem=None, sprite=None):
        self.rect = pygame.Rect(0, 0, 20, 20)
        self.rect.center = (x, y)
        self.cor = cor                  # usada só se o item não tiver sprite (quadrado de teste)
        self.pontos = pontos
        self.mensagem = mensagem        # fala da Sabrina ao pegar o item (None = sem fala)
        self.coletado = False
        self.imagem = carregar_sprite(sprite) if sprite else None
        self.fase = random.uniform(0, 2 * math.pi)  # faz o movimento de flutuação não ficar sincronizado entre os itens

    def aplicar_efeito(self, player):
        self.coletado = True
        return self.pontos

    def draw(self, tela):
        if self.coletado:
            return
        if self.imagem:
            # animação de flutuação: só o desenho se move, a hitbox (self.rect) fica parada
            segundos = pygame.time.get_ticks() / 1000
            deslocamento = round(math.sin(segundos * VELOCIDADE_FLUTUAR + self.fase) * AMPLITUDE_FLUTUAR)
            pos = self.imagem.get_rect(center=self.rect.center)
            pos.y += deslocamento
            tela.blit(self.imagem, pos)
        else:
            pygame.draw.rect(tela, self.cor, self.rect)


# 1. Limite (Roxo) - aumenta o pulo
class ColetavelPulo(Coletavel):
    def __init__(self, x, y):
        super().__init__(
            x, y,
            cor=(148, 0, 211),
            pontos=0,
            mensagem="Hihihi, agora que peguei esse item, consigo pular mais alto. Sou uma diva mesmo!",
            sprite="pena"
        )

    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        player.forca_pulo = max(-850, player.forca_pulo - 100)
        return super().aplicar_efeito(player)


# 2. Derivada (Laranja) - aumenta o dano do chicote
class ColetavelDano(Coletavel):
    def __init__(self, x, y):
        super().__init__(
            x, y,
            cor=(255, 69, 0),
            pontos=0,
            mensagem="Agora que peguei esse coletável, vou poder dar microfonadas com muito estilo nesses man-childs!",
            sprite="batom"
        )

    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        player.dano_chicote += 10
        return super().aplicar_efeito(player)


# 3. Integral (Azul) - aumenta a velocidade
class ColetavelVelocidade(Coletavel):
    def __init__(self, x, y):
        super().__init__(
            x, y,
            cor=(0, 191, 255),
            pontos=0,
            mensagem="UAU! Agora estou tão rápida quanto minha vontade de divar!",
            sprite="cafe"
        )

    def aplicar_efeito(self, player):
        # Limita a velocidade máxima em 600 para não ficar incontrolável
        barulho_coletaveis.play()
        player.velocidade = min(600, player.velocidade + 75)
        return super().aplicar_efeito(player)


# 4. Apenas aumenta pontos (Dourado)
class ColetavelPonto(Coletavel):
    def __init__(self, x, y):
        super().__init__(x, y, cor=(255, 215, 0), pontos=100, sprite="disco")

    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        return super().aplicar_efeito(player)


# 5. Dá mais vida (Verde)
class ColetavelVida(Coletavel):
    def __init__(self, x, y):
        super().__init__(x, y, cor=(50, 205, 50), pontos=0, sprite="coracao")

    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        player.vida = min(player.vida_maxima, player.vida + 25)
        return super().aplicar_efeito(player)