import pygame
import constants

barulho_coletaveis = pygame.mixer.Sound('assets/sounds/smw_coin.wav') 

class Coletavel:
  def __init__(self, x, y, cor):
    self.rect = pygame.Rect(0,0,20,20)
    self.rect.center = (x, y)
    self.cor = cor
    self.coletado = False

  def aplicar_efeito(self, player):
    """Método base: marca como coletado e retorna os pontos."""
    self.coletado = True
    return self.pontos

  def draw(self, tela):
    if not self.coletado:
      pygame.draw.rect(tela, self.cor, self.rect)

      
  import pygame

class Coletavel:
    def __init__(self, x, y, cor, pontos=0):
        self.rect = pygame.Rect(0, 0, 20, 20)
        self.rect.center = (x, y)
        self.cor = cor
        self.pontos = pontos
        self.coletado = False

    def aplicar_efeito(self, player):
        self.coletado = True
        return self.pontos

    def draw(self, tela):
        if not self.coletado:
            pygame.draw.rect(tela, self.cor, self.rect)


# 1. Limite (Roxo) - aumentar o pulo
class ColetavelPulo(Coletavel):
    def __init__(self, x, y):
        super().__init__(x, y, cor=(148, 0, 211), pontos=0)

    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        player.forca_pulo = max(-850, player.forca_pulo - 100)
        return super().aplicar_efeito(player)


# 2. Derivada (Laranja) - auemnta o dano do chicote
class ColetavelDano(Coletavel):
    def __init__(self, x, y):
        super().__init__(x, y, cor=(255, 69, 0), pontos=0)

    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        player.dano_chicote += 10
        return super().aplicar_efeito(player)


# 3. Integral (Azul) - aumenta a velocidade
class ColetavelVelocidade(Coletavel):
    def __init__(self, x, y):
        super().__init__(x, y, cor=(0, 191, 255), pontos=0)

    def aplicar_efeito(self, player):
        # Limita a velocidade máxima em 600 para não ficar incontrolável
        barulho_coletaveis.play()
        player.velocidade = min(600, player.velocidade + 75)
        return super().aplicar_efeito(player)

# 4. Apenas aumenta pontos (Dourado)
class ColetavelPonto(Coletavel):
    def __init__(self, x, y):
        super().__init__(x, y, cor=(255, 215, 0), pontos=100)

    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        return super().aplicar_efeito(player)
    
# 5. Dá mais vida (Verde)
class ColetavelVida(Coletavel):
    def __init__(self, x, y):
        super().__init__(x, y, cor=(50, 205, 50), pontos=0)
        
    
    def aplicar_efeito(self, player):
        barulho_coletaveis.play()
        player.vida = min(100, player.vida + 25)
        return super().aplicar_efeito(player)
  
        
