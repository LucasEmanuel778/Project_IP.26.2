import pygame
from constants import (ALTURA, LARGURA, CINZA, VERMELHO)

class Inimigo:
    def __init__(self, x, y):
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
            
        #isso faz com que o inimigo mude de direção ao colidir com as plataformas ou com as bordas da tela, além de fazer eles não sairem da plataforma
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
        cor = CINZA if self.tempo_flash > 0 else VERMELHO
        pygame.draw.rect(tela, cor, self.rect)