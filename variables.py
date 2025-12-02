import pygame

COLOR_PANTALLA = (50, 118, 80)
COLOR_BOTONES = (255, 0 ,0)
COLOR_TEXTO = (255,255,255)
COLOR_TITULO = (0,0,255)
COLOR_INGRESO_NOMBRE = (0,0,0)
COLOR_JUGADOR = (150, 75, 0)


#fuentes de texto

ancho_v = 1200
alto_v = 900


fondo_tablero = pygame.image.load("Tablero.png")
fondo_tablero = pygame.transform.scale(fondo_tablero, (ancho_v, alto_v))