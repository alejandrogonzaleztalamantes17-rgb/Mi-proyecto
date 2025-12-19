import pygame
import sys

# Inicializar Pygame
pygame.init()

# Establecer el tamaño de la ventana
ventana = pygame.display.set_mode((800, 600))

# Establecer el título de la ventana
pygame.display.set_caption("Riderlt")

# Definir el color de los bloques
color_bloque = (255, 0, 0)

# Definir el color del texto
color_texto = (255, 255, 255)

# Definir el color del botón
color_boton = (255, 0, 0)

# Lista para almacenar los bloques
bloques = []

# Fuente para el texto
fuente = pygame.font.Font(None, 36)

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if 350 < evento.pos[0] < 550 and 500 < evento.pos[1] < 550:
                if bloques:
                    bloques.pop()
            else:
                bloques.append(pygame.Rect(evento.pos[0] - 25, evento.pos[1] - 25, 50, 50))

    # Limpiar la ventana
    ventana.fill((0, 0, 0))

    # Dibujar los bloques
    for bloque in bloques:
        pygame.draw.rect(ventana, color_bloque, bloque)

    # Dibujar el texto
    texto = fuente.render("Riderlt Beta", True, color_texto)
    ventana.blit(texto, (350, 10))

    # Dibujar el botón
    pygame.draw.rect(ventana, color_boton, (350, 500, 200, 50))
    texto_boton = fuente.render("Eliminar Bloque", True, color_texto)
    ventana.blit(texto_boton, (360, 510))

    # Actualizar la ventana
    pygame.display.update()

    # Esperar un poco
    pygame.time.Clock().tick(60)
