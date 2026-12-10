import pygame
import random
from constants import ALTURA, LARGURA, VERMELHO

PASTA_IMAGENS = "assets/images"
SPRITES_BOSS = {1: "boss_fase1.png", 2: "boss_fase2.png"}
MOSTRAR_HITBOX = False  # True = contorno da hitbox

SPRITE_OLHA = True
_cache_sprites_boss = {}  # lê os arquivos só uma vez


def carregar_sprites_boss(altura):
    """Devolve {fase: {(flash, espelhado): imagem}}, recortados e reduzidos até a altura da hitbox."""
    if altura not in _cache_sprites_boss:
        sprites = {}
        for fase, arquivo in SPRITES_BOSS.items():
            imagem = pygame.image.load(f"{PASTA_IMAGENS}/{arquivo}").convert_alpha()

            imagem = imagem.subsurface(imagem.get_bounding_rect(min_alpha=40)).copy()

            # reduz até a altura da hitbox, mantendo a proporção
            proporcao = altura / imagem.get_height()
            novo_tamanho = (max(1, round(imagem.get_width() * proporcao)), altura)
            imagem = pygame.transform.smoothscale(imagem, novo_tamanho)

            # silhueta branca do desenho, usada no flash quando o boss toma dano
            flash = pygame.mask.from_surface(imagem).to_surface(
                setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0)
            )
            sprites[fase] = {
                # chave = (está piscando?, está espelhado?)
                (False, False): imagem,
                (False, True): pygame.transform.flip(imagem, True, False),
                (True, False): flash,
                (True, True): pygame.transform.flip(flash, True, False),
            }
        _cache_sprites_boss[altura] = sprites
    return _cache_sprites_boss[altura]


class Espinho:
    imagem = None  # sprite dos espinhos

    def __init__(self, x):
        self.largura = 40
        self.altura = 180
        self.dano = 20

        self.rect = pygame.Rect(x, ALTURA - self.altura, self.largura, self.altura)

        if Espinho.imagem is None:
            Espinho.imagem = Espinho.carregar_imagem(self.altura)

    @staticmethod
    def carregar_imagem(altura):
        imagem = pygame.image.load("assets/pilar/espinho.png").convert_alpha()

        imagem = imagem.subsurface(imagem.get_bounding_rect(min_alpha=40)).copy()

        proporcao = altura / imagem.get_height()
        novo_tamanho = (max(1, round(imagem.get_width() * proporcao)), altura)
        return pygame.transform.smoothscale(imagem, novo_tamanho)

    def draw(self, tela, ativo):
        if ativo:
            tela.blit(self.imagem, self.imagem.get_rect(midbottom=self.rect.midbottom))

        else:
            pygame.draw.rect(tela, VERMELHO, (self.rect.x, ALTURA - 8, self.largura, 8))

class PilarEscuridao:
    def __init__(self, x):
        self.largura = 120
        self.dano = 30

        self.rect = pygame.Rect(
            x, 0, self.largura, ALTURA
        )

        # codigo para carregar as spriters
        self.frames = []

        for i in range(4):
            imagem = pygame.image.load(f"assets/pilar/pilar_{i}.png").convert_alpha()

            largura, altura = imagem.get_size()

            corte_topo = int(altura * 0.10)
            corte_base = int(altura * 0.13)

            imagem = imagem.subsurface(pygame.Rect(0,corte_topo,largura,altura - corte_topo - corte_base)).copy()

            # faz a imagem ocupar do teto ao chão
            imagem = pygame.transform.scale(imagem, (self.largura, ALTURA + 45))
            
            self.frames.append(imagem)

        # controle da animação
        self.frame_atual = 0
        self.tempo_animacao = 0
        self.velocidade_animacao = 0.1

    def update(self, dt):
        self.tempo_animacao += dt

        while self.tempo_animacao >= self.velocidade_animacao:

            self.tempo_animacao -= self.velocidade_animacao

            self.frame_atual += 1

            if self.frame_atual >= len(self.frames):
                self.frame_atual = 0

    def draw(self, tela, ativo):

        if ativo:
            tela.blit(
                self.frames[self.frame_atual],
                (self.rect.x, self.rect.y + 20 - 40)
            )

        else:
            # pequeno aviso antes do ataque:
            pygame.draw.rect(
                tela, (180, 0, 255), self.rect, 2
            )
class Boss:
    def __init__(self, x, y):

        # Definindo a posição e tamanho do boss (1,5x maior que 80x120):
        largura = int(80 * 1.5)   # 120
        altura = int(120 * 1.5)   # 180
        self.rect = pygame.Rect(x, y - (altura - 120), largura, altura)
        self.pos_x = float(x)

        # Sprites de cada fase da batalha (e a versão branca do flash de dano):
        self.sprites = carregar_sprites_boss(self.rect.height)

        # Nome do Boss:
        self.nome = "Calculus, o Tomo Maldito"
        self.fonte_nome = pygame.font.SysFont("georgia", 24, bold = True)
        
        # Frase embaixo da barra de vida:
        self.frase = "∫ O conhecimento tem seu preço. ∞"
        self.fonte_frase = pygame.font.SysFont( "georgia", 16, italic = True)
        
        # Definindo os atributos do Boss
        self.hp_maximo = 300
        self.hp = self.hp_maximo
        self.velocidade = 120
        self.dano = 25
        self.direcao = -1

        # Criando a gravidade do Boss
        self.vel_y = 0
        self.gravidade = 1200

        # Agora, criando o sistema de combate:
        self.tempo_flash = 0
        self.cooldown = 2.0
        self.cooldown_atual = 0

        # Fases da batalha:
        self.fase = 1

        # Desenvolvimento da inteligência e comportamento do boss:
        self.estado = "movimentando"
        self.tempo_estado = 3.0
        self.ataque_atual = None
        self.ultimo_ataque = None
        self.distancia_minima = 150

        # Desenvolvimento dos ataques especiais ativos:
        self.espinhos = []
        self.pilar = None

        # Efeitos sonoros do Boss:     
        self.som_preparacao = pygame.mixer.Sound("assets/sounds/boss/preparacao.wav")
        self.som_espinhos = pygame.mixer.Sound("assets/sounds/boss/espinhos.wav")
        self.som_pilar = pygame.mixer.Sound("assets/sounds/boss/pilar.wav")
        self.som_dano_boss = pygame.mixer.Sound("assets/sounds/boss/dano_boss.wav")
        self.som_segunda_fase_boss = pygame.mixer.Sound("assets/sounds/boss/segunda_fase_boss.wav")
        self.som_morte_boss = pygame.mixer.Sound("assets/sounds/boss/morte_boss.wav")

        # Ajustando o volume dos efeitos:
        self.som_preparacao.set_volume(0.4)
        self.som_espinhos.set_volume(0.4)
        self.som_pilar.set_volume(0.4)
        self.som_dano_boss.set_volume(0.3)
        self.som_segunda_fase_boss.set_volume(0.4)
        self.som_morte_boss.set_volume(0.4)

    def tomar_dano(self, dano):
        self.hp -= dano
        self.som_dano_boss.play()
        self.tempo_flash = 0.15
    
        if self.hp < 0:
            self.hp = 0
            self.som_morte_boss.play()
    
    def movimentar (self, dt, player):
        distancia = player.rect.centerx - self.rect.centerx

        if distancia > 0:
            self.direcao = 1
        else:
            self.direcao = -1

        if abs(distancia) > self.distancia_minima:
            self.pos_x += self.velocidade * self.direcao * dt

        self.rect.x = round(self.pos_x)

        #Colocando os limitesa do cenário
        if self.rect.left < 0:
            self.rect.left = 0
            self.pos_x = float(self.rect.x)

        elif self.rect.right > LARGURA:
            self.rect.right = LARGURA
            self.pos_x = float(self.rect.x)
    
    def escolher_ataque(self):
        ataques = ["espinhos", "pilar"]

        if self.ultimo_ataque in ataques:
            ataques.remove(self.ultimo_ataque)

        self.ataque_atual = random.choice(ataques)
        self.ultimo_ataque = self.ataque_atual
    
    def gerar_espinhos(self):
        self.espinhos = []

        for x in range(40, LARGURA - 40, 120):
            espinho = Espinho(x)
            
            if self.fase == 2:
                espinho.dano = 25

            self.espinhos.append(espinho)
    
    def gerar_pilar(self):
        if self.direcao == 1:
            x = self.rect.right + 10
        else:
            x = self.rect.left - 130

        x = max(0, min(x, LARGURA - 120))

        self.pilar = PilarEscuridao(x)
        if self.fase == 2:
            self.pilar.dano = 40
    
    def verificar_fase(self):
        if self.fase == 1 and self.hp <= self.hp_maximo / 2:
            self.fase = 2
            self.som_segunda_fase_boss.play()
            self.velocidade = 180
            self.dano = 35

            self.frase = "∞ O infinito não terá piedade. ∞"

            print("Calculus entrou na segunda fase!")
    
    def update(self, dt, player, plataformas):

        if self.hp <= 0:
            return

        self.verificar_fase()
        
        if self.tempo_flash > 0:
            self.tempo_flash -= dt

        self.tempo_estado -= dt

        # Estado de movimentação
        if self.estado == "movimentando":
            self.movimentar(dt, player)

            if self.tempo_estado <= 0:
                self.escolher_ataque()

                if self.ataque_atual == "espinhos":
                    self.gerar_espinhos()

                elif self.ataque_atual == "pilar":
                    self.gerar_pilar()

                self.estado = "preparando"
                self.som_preparacao.play()
                self.tempo_estado = 1.0 if self.fase == 1 else 0.7
        
        # Estado de preparação
        elif self.estado == "preparando":

            if self.tempo_estado <= 0:
                self.estado = "atacando"
                if self.ataque_atual == "espinhos":
                    self.som_espinhos.play()

                elif self.ataque_atual == "pilar":
                    self.som_pilar.play()
                self.tempo_estado = 1.5 if self.fase == 1 else 2.0

                print("Ataque:", self.ataque_atual)

        # Estado de ataque
        elif self.estado == "atacando":

            if self.ataque_atual == "espinhos":
                for espinho in self.espinhos:
                    if espinho.rect.colliderect(player.rect):
                        player.tomar_dano(espinho.dano)

            
            elif self.ataque_atual == "pilar":
                if self.pilar is not None:
                    self.pilar.update(dt)

                    if self.pilar.rect.colliderect(player.rect):
                        player.tomar_dano(self.pilar.dano)
            
            if self.tempo_estado <= 0:
                self.espinhos.clear()
                self.pilar = None
                self.estado = "recuperando"
                self.tempo_estado = 1.0 if self.fase == 1 else 0.6

        # Estado de recuperação
        elif self.estado == "recuperando":

            if self.tempo_estado <= 0:
                self.estado = "movimentando"
                self.tempo_estado = 3.0 if self.fase == 1 else 1.5

    def draw(self, tela):
        olhando = self.direcao == 1
        espelhar = olhando != SPRITE_OLHA
        imagem = self.sprites[self.fase][(self.tempo_flash > 0, espelhar)]

        # alinha pelos pés: o desenho fica centralizado na hitbox, com a base encostada nela
        tela.blit(imagem, imagem.get_rect(midbottom=self.rect.midbottom))

        if MOSTRAR_HITBOX:
            pygame.draw.rect(tela, (0, 255, 0), self.rect, 1)

        if self.ataque_atual == "espinhos":

            if self.estado in ("preparando", "atacando"):

                for espinho in self.espinhos:
                    espinho.draw(tela,self.estado == "atacando")
        elif self.ataque_atual == "pilar":
                if self.pilar is not None:
                    if self.estado in ("preparando", "atacando"):
                        self.pilar.draw(tela, self.estado == "atacando")

    def desenhar_barra_vida(self, tela):

        largura = 400
        altura = 24

        x = (LARGURA - largura) // 2
        y = 40

        # Nome do Boss acima da barra
        texto_nome = self.fonte_nome.render(self.nome, True, (200, 170, 100))

        posicao_nome = texto_nome.get_rect(center=(LARGURA // 2, y - 18))

        tela.blit(texto_nome, posicao_nome)

        # fundo da barra de vida
        pygame.draw.rect(tela, (40, 20, 30), (x, y, largura, altura))

        # Quantidade de segmentos:
        segmentos = 30
        largura_segmento = largura / segmentos

        proporcao = self.hp / self.hp_maximo

        if self.fase == 1:
            cor_vida = (190, 20, 50)
        else:
            cor_vida = (147, 51, 234)

        # agora, vou desenhar os segmentos de vida:
        for i in range(segmentos):
            if i / segmentos < proporcao:
                pygame.draw.rect(tela, cor_vida, (int(x + i * largura_segmento), y + 3, int (largura_segmento) - 2, altura - 6))

        # colocando uma borda dourada:
        pygame.draw.rect(tela, (200, 170, 100), (x, y, largura, altura), 2)

       # Frase abaixo da barra de vida
        texto_frase = self.fonte_frase.render(self.frase, True, (185, 155, 206))

        posicao_frase = texto_frase.get_rect(center=(LARGURA // 2, y + altura + 15))

        tela.blit(texto_frase, posicao_frase)