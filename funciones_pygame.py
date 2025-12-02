import random
from preguntas_original import *
import pygame
from variables import *

tablero_juego_de_la_vida = [
    {"casillero": "PARTIDA", "puntos": 0},
    {"casillero": "TRIVIA", "puntos": 0},
    {"casillero": "Dia de cobro", "puntos": +3000},
    {"casillero": "Tiene un hijo", "puntos": -3000},
    {"casillero": "Compra un auto", "puntos": -3000},
    {"casillero": "TRIVIA", "puntos": 0},
    {"casillero": "Gana la loteria", "puntos": +3000},
    {"casillero": "Compra una casa", "puntos": -3000},
    {"casillero": "Mala inversion", "puntos": -3000},
    {"casillero": "TRIVIA", "puntos": 0},
    {"casillero": "Dia de cobro", "puntos": +3000},
    {"casillero": "Tiene un hijo", "puntos": -3000},
    {"casillero": "TRIVIA", "puntos": 0},
    {"casillero": "Buena inversion", "puntos": +3000},
    {"casillero": "TRIVIA", "puntos": 0},
    {"casillero": "Vende el auto", "puntos": +3000},
    {"casillero": "Fin", "puntos": 0},
]

posiciones_tablero = [
    (203, 185),  # INICO
    (418, 193),  # TRIVIA
    (566, 203),  # DIA DE COBRO
    (786, 205),  # TIENE UN HIJO
    (936, 203),  # COMPRA UN AUTO
    (924, 436),  # TRIVIA
    (728, 439),  # GANA LA LOTERÍA
    (387, 434),  # COMPRA UNA CASA
    (270, 433),  # MALA INVERSION
    (126, 475),  # TRIVIA
    (130, 693),  # DIA DE COBRO
    (231, 719),  # TIENE UN HIJO
    (351, 720),  # TRIVIA
    (467, 725),  # BUENA INVERSION
    (576, 722),  # TRIVIA
    (692, 715),  # VENDE EL AUTO
    (869, 714),  # FIN
    ]



def jugar_JuegoDeLaVida(pantalla, fuente, fondo_tablero):

    nombre = pedir_nombre_pygame(pantalla, fuente)
    tablero = tablero_juego_de_la_vida
    preguntas = preguntas_original.copy()

    jugador = {
        "nombre": nombre,
        "posicion": 0,
        "puntos": 15000
    }

    rectangulo_Tirar_dados = pygame.Rect(202, 523, 700, 100)
    texto_Tirar = fuente.render("Presione ESPACIO para tirar", True, COLOR_TEXTO)
    
    boton_menu = dibujar_boton_menu(pantalla, fuente)

    bandera_jugar = True
    while bandera_jugar:

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    turno = procesar_turno(pantalla,fondo_tablero,  fuente, jugador, tablero, preguntas)
                    if not turno:
                        guardar_puntaje(jugador["nombre"], jugador["puntos"])
                        pantalla_fin_juego(pantalla, fondo_tablero, fuente, jugador)
                        bandera_jugar = False
            if evento.type == pygame.MOUSEBUTTONDOWN:
                print(evento.pos)
                if boton_menu.collidepoint(evento.pos):
                    bandera_jugar = False



        pantalla.blit(fondo_tablero, (0,0))

        pygame.draw.rect(pantalla, COLOR_BOTONES, rectangulo_Tirar_dados)
        pantalla.blit(texto_Tirar,(rectangulo_Tirar_dados.x +20 , rectangulo_Tirar_dados.y +40))

        mostrar_hud_tablero(pantalla, fuente, jugador)
        pygame.display.flip()


def pedir_nombre_pygame(pantalla, fuente):

    nombre = ""
    ingreso_rect = pygame.Rect(300, 350, 600, 70)

    bandera = True
    while bandera:
        
        pantalla.fill(COLOR_PANTALLA)

        texto = fuente.render("INGRESE SU NOMBRE:", True, COLOR_TEXTO)
        pantalla.blit(texto, (350, 250))

        pygame.draw.rect(pantalla, COLOR_INGRESO_NOMBRE, ingreso_rect)
        texto_nombre = fuente.render(nombre, True, COLOR_TEXTO)
        pantalla.blit(texto_nombre, (ingreso_rect.x +10, ingreso_rect.y +15))

        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_BACKSPACE: #tecla de borrar
                    nombre = nombre[0:-1]

                elif evento.key == pygame.K_RETURN: #tecla enter
                    if nombre != "":
                        return nombre
                    
                else:
                    if len(nombre) <= 15:
                        nombre += evento.unicode

def procesar_turno(pantalla, fondo,  fuente, jugador:dict, tablero:list, preguntas:list):

    bandera = True
    mover_jugador(pantalla, fondo, fuente, jugador)

    if jugador["posicion"] >= len(tablero)- 1:
        jugador["posicion"] = len(tablero)-1

    if jugador["posicion"] == len(tablero)- 1:
        texto_fin = "\nLLEGASTE AL FINAL DEL TABLERO\n"
        mostrar_en_tablero(pantalla, fondo, fuente, texto_fin, jugador)
        pygame.time.wait(1200)
        bandera = False

    if bandera:
        casillero = obtener_casillero(pantalla,fondo,  fuente, tablero, jugador)
        if casillero["casillero"] == "TRIVIA":
            puntos_trivia = hacer_trivia(pantalla,fondo, fuente, preguntas, jugador)
            jugador["puntos"] += puntos_trivia

        jugador["puntos"] = aplicar_casillero(pantalla, fondo, fuente, jugador["puntos"], casillero, jugador)
        texto_puntos = f"sus puntos son ${jugador["puntos"]}"
        mostrar_en_tablero(pantalla, fondo, fuente, texto_puntos, jugador)
        pygame.time.wait(1200)

    return bandera

def mover_jugador(pantalla, fondo,  fuente, jugador:dict):

    tirada = tirar_dados(pantalla, fondo, fuente, jugador)
    jugador["posicion"] += tirada

def tirar_dados(pantalla,fondo ,fuente, jugador):
    tirada = random.randint(1,6)
    texto_dado = f"Usted ha tirado el dado, saco el numero {tirada}"
    mostrar_en_tablero(pantalla, fondo, fuente, texto_dado, jugador)
    pygame.time.wait(1200)

    return tirada

def obtener_casillero(pantalla,fondo, fuente, tablero:list, jugador:dict):
    casillero = tablero[jugador["posicion"]]
    texto_casillero = f"Caiste en la casilla - {tablero[jugador["posicion"]]["casillero"]}"
    mostrar_en_tablero(pantalla, fondo, fuente, texto_casillero, jugador)
    pygame.time.wait(1200)

    return casillero

def hacer_trivia(pantalla,fondo, fuente, preguntas:list, jugador):

    pregunta_seleccionada = random.choice(preguntas)

    rect_trivia = pygame.Rect(150, 160, 900, 480)

    boton_A = pygame.Rect(200, 350, 800, 70)
    boton_B = pygame.Rect(200, 450, 800, 70)
    boton_C = pygame.Rect(200, 550, 800, 70)

    texto_pregunta = pregunta_seleccionada["pregunta"]
    texto_A = f"A) {pregunta_seleccionada["respuesta_a"]}"
    texto_B = f"B) {pregunta_seleccionada["respuesta_b"]}"
    texto_C = f"C) {pregunta_seleccionada["respuesta_c"]}"

    eleccion = ""

    tiempo_trivia = 20
    timer_segundos = pygame.USEREVENT
    pygame.time.set_timer(timer_segundos,1000) #1000 es 1 segundo

    bandera = True
    while bandera:

        lista_eventos = pygame.event.get()
        for evento in lista_eventos:
        
            if evento.type == pygame.QUIT:
                bandera = False
            
            if evento.type == timer_segundos:
                tiempo_trivia -= 1
                if tiempo_trivia <= 0 :
                    eleccion = "Fin del tiempo"
                    bandera = False

            if evento.type == pygame.MOUSEBUTTONDOWN:
                pos = evento.pos

                if boton_A.collidepoint(pos):
                    eleccion = "a"
                    bandera = False
                elif boton_B.collidepoint(pos):
                    eleccion = "b"
                    bandera = False
                elif boton_C.collidepoint(pos):
                    eleccion = "c"
                    bandera = False
        
        pygame.draw.rect(pantalla, COLOR_INGRESO_NOMBRE, rect_trivia)

        lineas = dividir_texto_en_lineas(texto_pregunta, fuente, 820)

        y = 220  
        for linea in lineas:
            mostrar_texto(pantalla, fuente, linea, 180, y)
            y += 40  

        pygame.draw.rect(pantalla, COLOR_BOTONES, boton_A)
        mostrar_texto(pantalla, fuente, texto_A, 220, 370)

        pygame.draw.rect(pantalla, COLOR_BOTONES, boton_B)
        mostrar_texto(pantalla, fuente, texto_B, 220, 470)

        pygame.draw.rect(pantalla, COLOR_BOTONES, boton_C)
        mostrar_texto(pantalla, fuente, texto_C, 220, 570)

        texto_tiempo = fuente.render(f"Tiempo: {tiempo_trivia}", True, COLOR_TEXTO)
        pantalla.blit(texto_tiempo,(800,160))

        pygame.display.flip()

    if eleccion == pregunta_seleccionada["respuesta_correcta"]:
        puntos_trivia = 3000
        mensaje = "Respuesta correcta, ganas 3000 puntos"
    elif eleccion == "Fin del tiempo":
        puntos_trivia = -3000
        mensaje = "Fin del tiempo, perdes 3000 puntos"
    else:
        puntos_trivia = -3000
        mensaje = "Respuesta incorrecta, perdes 3000 puntos"

    mostrar_en_tablero(pantalla, fondo, fuente, mensaje, jugador)
    pygame.time.wait(1200)

    preguntas.remove(pregunta_seleccionada)

    return puntos_trivia

def aplicar_casillero(pantalla,fondo,  fuente, puntos:int, evento:dict, jugador):

    mensaje = ""
    cambio_puntos = evento["puntos"]
    if cambio_puntos > 0:
        mensaje = f"¡Ganaste ${cambio_puntos} por caer en la casilla {evento["casillero"]}!"
    elif cambio_puntos < 0: 
        mensaje = f"Perdiste ${cambio_puntos} por caer en la casilla {evento["casillero"]}"

    if mensaje != "":
        mostrar_en_tablero(pantalla, fondo, fuente, mensaje, jugador)
        pygame.time.wait(1200)

    puntos_nuevos = puntos + evento["puntos"]
    return puntos_nuevos

def guardar_puntaje (nombre:str, puntos:int, archivo:str = "Tabla_de_puntajes.csv"):

    with open(archivo, "a") as archivo:
        archivo.write(f"{nombre} ----> {puntos}\n")
        archivo.close()

def mostrar_puntaje_pantalla(pantalla,fuente, archivo="Tabla_de_puntajes.csv"):

    pantalla.fill((COLOR_PANTALLA))

    nombres = []
    puntos = []

    try: 
        with open(archivo, "r") as arch:
            for linea in arch:
                if "---->" in linea:
                    partes = linea.split("---->")
                    nombre = partes[0]
                    puntaje = int(partes[1])
                    nombres.append(nombre)
                    puntos.append(puntaje)
    except FileNotFoundError:
        nombres = []
        puntos = []

    if len(puntos) == 0:
        texto = fuente.render("No hay puntajes aún", True, (COLOR_TEXTO))
        pantalla.blit(texto, (350, 200))
    else:
        ordenar_puntajes_burbuja(nombres, puntos)

        y = 150
        for i in range(len(nombres)):
            texto = fuente.render(f"{nombres[i]} ----> {puntos[i]}", True, (COLOR_TEXTO))
            pantalla.blit(texto, (350, y))
            y += 50

    mostrar_boton_volver(pantalla,fuente)

def mostrar_boton_volver (pantalla, fuente):

    boton_volver = pygame.Rect(450, 700, 300, 60)
    pygame.draw.rect(pantalla, COLOR_BOTONES, boton_volver)

    texto_volver = fuente.render("VOLVER", True, COLOR_TEXTO)
    pantalla.blit(texto_volver, (boton_volver.x + 70, boton_volver.y + 10))

    pygame.display.flip()

    bandera_pantalla_de_puntajes = True

    while bandera_pantalla_de_puntajes:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if boton_volver.collidepoint(evento.pos):
                    bandera_pantalla_de_puntajes = False

def ordenar_puntajes_burbuja(nombres, puntos):

    for i in range(len(puntos)-1):
        for j in range(i + 1, len(puntos)):

            if puntos[i] < puntos[j]:

                aux = puntos[j]
                puntos[j] = puntos[i]
                puntos[i] = aux

                aux_nom = nombres[j]
                nombres[j] = nombres[i]
                nombres[i] = aux_nom

def pantalla_fin_juego(pantalla, fondo, fuente, jugador):

    pantalla.blit(fondo, (0,0))

    rect_final = pygame.Rect(150, 180, 900, 460)

    texto1 = fuente.render("¡FIN DEL JUEGO!", True, COLOR_TEXTO)
    texto2 = fuente.render(f"Puntaje final: ${jugador['puntos']}", True, COLOR_TEXTO)
    texto3 = fuente.render("Presione ENTER para volver al menú", True, COLOR_TEXTO)

    pygame.draw.rect(pantalla, COLOR_PANTALLA, rect_final)
    pantalla.blit(texto1, (250, 250))
    pantalla.blit(texto2, (250, 320))
    pantalla.blit(texto3, (250, 450))

    mostrar_hud_tablero(pantalla, fuente, jugador)

    pygame.display.flip()

    # Esperar a que el usuario presione ENTER
    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    esperando = False

def dibujar_jugador(pantalla, x, y):
    pygame.draw.circle(pantalla, COLOR_JUGADOR, (x, y), 40)

def mostrar_texto(pantalla, fuente, texto, x, y):
    
    base = fuente.render(texto, True, COLOR_TEXTO)
    pantalla.blit(base, (x, y))

def mostrar_en_tablero(pantalla, fondo, fuente, texto, jugador):

    pantalla.blit(fondo, (0,0))
    mostrar_texto(pantalla, fuente, texto, 100, 50)
    mostrar_hud_tablero(pantalla, fuente, jugador)

    pygame.display.flip()

def mostrar_datos_hud(pantalla, fuente, jugador):

    plata = jugador["puntos"]
    nombre = jugador["nombre"]
    texto_plata = fuente.render(f"${plata}", True, COLOR_TEXTO)
    texto_nombre = fuente.render(f"{nombre}", True, COLOR_TEXTO)


    pantalla.blit(texto_plata, (1050, 56))
    pantalla.blit(texto_nombre, (1050, 96))

    dibujar_boton_menu(pantalla, fuente)

def mostrar_hud_tablero(pantalla,fuente,jugador):


    mostrar_datos_hud(pantalla,fuente, jugador)
    x, y = posiciones_tablero[jugador["posicion"]]
    dibujar_jugador(pantalla, x, y)

def dibujar_boton_menu (pantalla, fuente):

    boton_menu = pygame.Rect(800, 823, 370, 50)
    texto_menu = fuente.render("VOLVER AL MENU", True, COLOR_TEXTO)

    pygame.draw.rect(pantalla, COLOR_BOTONES, boton_menu)
    pantalla.blit(texto_menu, (boton_menu.x + 10, boton_menu.y + 10))

    return boton_menu

def dividir_texto_en_lineas(texto, fuente, ancho_max):
    palabras = texto.split()
    lineas = []
    linea = ""

    for palabra in palabras:
        if fuente.size(linea + palabra)[0] < ancho_max: #.size me dice cuantos pixeles de x ocupa el texto
            linea += palabra + " "
        else:
            lineas.append(linea)
            linea = palabra + " "

    lineas.append(linea)
    return lineas

def pantalla_fin_juego(pantalla, fondo, fuente, jugador):

    pantalla.blit(fondo, (0,0))

    rect_final = pygame.Rect(150, 180, 900, 460)

    texto1 = fuente.render("¡FIN DEL JUEGO!", True, COLOR_TEXTO)
    texto2 = fuente.render(f"Puntaje final: ${jugador['puntos']}", True, COLOR_TEXTO)
    texto3 = fuente.render("Presione ENTER para volver al menú", True, COLOR_TEXTO)

    pygame.draw.rect(pantalla, COLOR_PANTALLA, rect_final)
    pantalla.blit(texto1, (250, 250))
    pantalla.blit(texto2, (250, 320))
    pantalla.blit(texto3, (250, 450))

    mostrar_hud_tablero(pantalla, fuente, jugador)

    pygame.display.flip()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    esperando = False
