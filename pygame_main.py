import pygame
from funciones_pygame import *
from variables import *


pygame.init()

#ventana
pantalla = pygame.display.set_mode((ancho_v,alto_v))

#titulo del juego
pygame.display.set_caption("Juego de la vida")

#fuentes de texto
fuente_letras = pygame.font.SysFont("Arial", 40)
fuente_titulos = pygame.font.SysFont("Arcade", 150)

#texto
texto_titulo = fuente_titulos.render("JUEGO DE LA VIDA", True, COLOR_TEXTO)
texto_jugar = fuente_letras.render("JUGAR", True, COLOR_TEXTO)
texto_puntajes = fuente_letras.render("PUNTAJES", True, COLOR_TEXTO)
texto_salir = fuente_letras.render("SALIR", True, COLOR_TEXTO)

#botones
rectangulo_titulo = pygame.Rect(80, 160, 1040, 160)
boton_jugar = pygame.Rect(400, 550, 400, 80)
boton_puntajes = pygame.Rect(400, 650, 400, 80)
boton_salir = pygame.Rect(400, 750, 400, 80)

bandera = True

while bandera:
    lista_eventos = pygame.event.get()
    for evento in lista_eventos:
        
        if evento.type == pygame.QUIT:
            bandera = False

        if evento.type == pygame.MOUSEBUTTONDOWN:
            
            if boton_puntajes.collidepoint(evento.pos):
                mostrar_puntaje_pantalla(pantalla, fuente_letras)

            elif boton_salir.collidepoint(evento.pos):
                bandera = False

            elif boton_jugar.collidepoint(evento.pos):
                jugar_JuegoDeLaVida(pantalla, fuente_letras, fondo_tablero)

            

    pantalla.fill(COLOR_PANTALLA)

    pygame.draw.rect(pantalla, COLOR_TITULO, rectangulo_titulo)
    pantalla.blit(texto_titulo,(rectangulo_titulo.x +20 , rectangulo_titulo.y +40))

    pygame.draw.rect(pantalla, COLOR_BOTONES, boton_jugar)
    pantalla.blit(texto_jugar,(boton_jugar.x + 130 ,boton_jugar.y + 20))

    pygame.draw.rect(pantalla, COLOR_BOTONES, boton_puntajes)
    pantalla.blit(texto_puntajes, (boton_puntajes.x + 100, boton_puntajes.y + 20))

    pygame.draw.rect(pantalla, COLOR_BOTONES, boton_salir)
    pantalla.blit(texto_salir, (boton_salir.x + 150, boton_salir.y + 20))

    pygame.display.flip()
    
pygame.quit()