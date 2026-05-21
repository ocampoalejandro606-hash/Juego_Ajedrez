import pygame

pygame.init()

WIDTH = 900
HEIGHT = 900

screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Colores
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

# Tamaño de cada casilla
SQUARE_SIZE = WIDTH // 8

while True:

    # Dibujar tablero
    for row in range(8):
        for col in range(8):

            # Alternar colores
            if (row + col) % 2 == 0:
                color = WHITE
            else:
                color = GRAY

            pygame.draw.rect(
                screen,
                color,
                (col * SQUARE_SIZE,
                 row * SQUARE_SIZE,
                 SQUARE_SIZE,
                 SQUARE_SIZE)
            )

    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    pygame.display.update()