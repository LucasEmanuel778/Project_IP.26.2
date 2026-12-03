import pygame

PASTA_SONS = "assets/sounds/"


class AudioManager:
    """Centraliza a música de fundo e os efeitos sonoros do jogo."""

    # nome usado no código -> arquivo em assets/sounds/
    EFEITOS = {
        "pausa": "smw_pause.wav",
        "moeda": "smw_coin.wav",
        "pulo": "smw_jump.wav",
        "quebrar_bloco": "smw_break_block.wav",
    }

    def __init__(self, volume_musica=0.05):
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        pygame.mixer.music.load(PASTA_SONS + "musica_fundo.mp3")
        pygame.mixer.music.set_volume(volume_musica)

        self.efeitos = {
            nome: pygame.mixer.Sound(PASTA_SONS + arquivo)
            for nome, arquivo in self.EFEITOS.items()
        }

    # --- Música ---
    def tocar_musica(self):
        """Toca a música em loop, sempre do início."""
        pygame.mixer.music.play(-1)

    def pausar_musica(self):
        pygame.mixer.music.pause()

    def retomar_musica(self):
        pygame.mixer.music.unpause()

    def parar_musica(self):
        pygame.mixer.music.stop()

    # --- Efeitos ---
    def tocar_efeito(self, nome):
        """Toca um efeito pelo nome (ver EFEITOS). Ignora nomes inexistentes."""
        efeito = self.efeitos.get(nome)
        if efeito:
            efeito.play()