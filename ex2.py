import pygame
import random


pygame.init()

tela= pygame.display.set_mode((300,200))
pygame.display.set_caption("Tocando musica")

pygame.mixer_music.load('musica.mp3')
pygame.mixer.music.play()

executando=True
while executando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.mixer.music.stop()
            executando=False
    r=random.randint(0,225)
    g=random.randint(0,225)
    b=random.randint(0,225)
    tela.fill((r,g,b))
    pygame.display.flip()

    pygame.time.Clock().tick(5)

pygame.quit