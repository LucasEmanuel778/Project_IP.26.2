import pygame
from constants import LARGURA, ALTURA
from assets.fases.dados_fases import FASES
from src.entities.inimigos import Inimigo
from src.entities.coletavel import (
    ColetavelPulo, ColetavelDano, ColetavelVelocidade,
    ColetavelPonto, ColetavelVida
)
from src.entities.boss import Boss

MAPA_COLETAVEIS = {
    "pulo": ColetavelPulo,
    "dano": ColetavelDano,
    "velocidade": ColetavelVelocidade,
    "ponto": ColetavelPonto,
    "vida": ColetavelVida,
}


class LevelManager:
    def __init__(self):
        self.cenarios = []
        self.indice_atual = 0
        self.cenario_atual = None
        self.resetar_todos()

    def resetar_todos(self):
        """Instancia os 5 cenários do zero (chamar ao iniciar ou reiniciar partida)."""
        self.cenarios = []
        self.indice_atual = 0

        for dados in FASES:
            imagem = pygame.image.load(dados["cenario"]).convert()
            fundo_escalado = pygame.transform.scale(imagem, (LARGURA, ALTURA))

            plataformas = [pygame.Rect(*p) for p in dados["plataformas"]]
            coletaveis = [
                MAPA_COLETAVEIS[tipo](x, y)
                for tipo, x, y in dados["coletaveis"]
            ]
            inimigos = [Inimigo(*dados_inimigo) for dados_inimigo in dados["inimigos"]]

            self.cenarios.append({
                "fundo": fundo_escalado,
                "plataformas": plataformas,
                "coletaveis": coletaveis,
                "inimigos": inimigos,
                "boss": None,
            })

        self.cenarios[-1]["boss"] = Boss(LARGURA - 150, ALTURA - 120)
        self.cenario_atual = self.cenarios[0]

    def avancar_direita(self):
        if self.indice_atual < len(self.cenarios) - 1:
            self.indice_atual += 1
            self.cenario_atual = self.cenarios[self.indice_atual]
            return True
        return False

    def voltar_esquerda(self):
        if self.indice_atual > 0:
            self.indice_atual -= 1
            self.cenario_atual = self.cenarios[self.indice_atual]
            return True
        return False