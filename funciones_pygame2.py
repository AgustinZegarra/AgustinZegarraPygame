import random
from preguntas_original import *
import pygame
from variables import *

#TABLERO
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
#MENU PRINCIPAL

def pausar():
    print(input("Presione ENTER para continuar........"))

def printear_menu():

    print(f"-----MENU PRINCIPAL-----")
    print("1- Jugar\n" \
    "2- Tabla de puntajes\n" \
    "3- Salir")

def verificar_menu(pregunta_menu:str):

    while pregunta_menu != "1" and pregunta_menu != "2" and pregunta_menu != "3":
        pregunta_menu = input("Eliga una opcion valida(1,2,3): ")

    return pregunta_menu

def iniciar_menu_principal():

    printear_menu()
    pregunta_menu = input("Eliga una opcion(1,2,3): ")
    pregunta_menu = verificar_menu(pregunta_menu)
    return pregunta_menu

#OPCION 1 JUEGO DE LA VIDA

def iniciar_juego_de_la_vida():

    tablero = tablero_juego_de_la_vida
    jugador = iniciar_jugador(tablero)
    preguntas = preguntas_original.copy()

    bandera = True
    while bandera:
        bandera = procesar_turno(jugador, tablero, preguntas)

    print(f"Partida finalizada, Puntaje de {jugador["nombre"]} guardado en la tabla de puntos")
    print(f"Terminaste con un total de: ${jugador["puntos"]}\n")
    guardar_puntaje(jugador["nombre"], jugador["puntos"])

def iniciar_jugador(tablero:list):
    nombre = input("Ingrese su nombre: ")
    nombre = verificar_nombre(nombre)

    posicion = 0
    puntos = 12000
    print(f"\n¡Bienvenido {nombre}!")
    print(f"Estás en la casilla: {tablero[posicion]["casillero"]}")
    print(f"Comenzás con ${puntos}\n")

    jugador = {
        "nombre": nombre,
        "posicion": posicion,
        "puntos": puntos
    }
    
    return jugador

def verificar_nombre (nombre:str):

    while len(nombre) == 0 or verificar_espacios(nombre):
        nombre = input("Error. debe ingrese su nombre: ")
    return nombre

def verificar_espacios(nombre:str):

    espacio = False
    for i in nombre:
        if i == " ":
            espacio = True
    return espacio


def procesar_turno(pantalla, fondo,  fuente, jugador:dict, tablero:list, preguntas:list):

    bandera = True
    mover_jugador(pantalla, fondo, fuente, jugador)

    if jugador["posicion"] >= len(tablero)- 1:
        jugador["posicion"] = len(tablero)-1

    if jugador["posicion"] >= len(tablero)- 1:
        texto_fin = "\n¡LLEGASTE AL FINAL DEL TABLERO!\n"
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
    texto_casillero = f"Caiste en la casilla ----> {tablero[jugador["posicion"]]["casillero"]}"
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
        pygame.draw.rect(pantalla, COLOR_TEXTO, rect_trivia, 4)

        lineas = dividir_texto_en_lineas(texto_pregunta, fuente, 820)

        y = 220  # posición inicial vertical
        for linea in lineas:
            mostrar_texto(pantalla, fuente, linea, 180, y)
            y += 40  # baja 40 píxeles por cada línea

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

def validar_respuesta_trivia():

    respuesta = input("Ingrese su respuesta (a/b/c): ")

    if verificar_mayuscula(respuesta):
        respuesta = cambiar_letra_minus_mayus(respuesta, booleano= False)

    while respuesta != "a" and respuesta != "b" and respuesta != "c":
        respuesta = input("error. Ingrese una respuesta valida (a/b/c)")

        if verificar_mayuscula(respuesta):
            respuesta = cambiar_letra_minus_mayus(respuesta, booleano= False)

    return respuesta

def verificaion_puntos_trivia(respuesta:str, pregunta_seleccionada:dict):
    if respuesta == pregunta_seleccionada["respuesta_correcta"]:
        puntos_trivia = 3000
        print(f"Respuesta correcta usted gana ${puntos_trivia}")
    else:
        puntos_trivia = -3000
        print(f"Respuesta incorrecta usted pierde ${puntos_trivia}")
    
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

#PASAR A MINUSCULA

def verificar_mayuscula(letra:str):
    """Verifica si un caracter es mayuscula.
    Recibe un caracter.
    Devuelve True si es mayuscula, False si no lo es o le pasaron algo mas largo que un solo caracter.
    """
    mayuscula = False
    if len(letra) == 1:
        if (ord(letra) >= 65 and ord(letra) <= 90) or ord(letra) == 165 or ord(letra) == 209:
            mayuscula = True
    return mayuscula

def cambiar_letra_minus_mayus(letra:str, booleano:bool = True) -> str:
    """Cambia una letra de mayuscula a minuscula o viceversa dependiendo del booleano indicado. Si la letra ya esta en el formato indicado no realiza ningun cambio y la devuelve igual.
    Recibe una letra (string de un carácter) y un booleano (True por defecto para convertir a mayúsculas).
    Devuelve una letra convertida o el mismo valor si no es un carácter único."""
    if type(letra) == str and len(letra) == 1:
        if booleano and verificar_minuscula(letra):
            letra = chr(ord(letra) - 32) 
        elif not booleano and verificar_mayuscula(letra):
            letra = chr(ord(letra) + 32) 
    return letra

def verificar_minuscula(letra:str):
    """Verifica si un caracter es minuscula.
    Recibe un caracter.
    Devuelve True si es minusucla, False si no lo es o le pasaron algo mas largo que un solo caracter.
    """
    minuscula = False
    if len(letra) == 1:
        if (ord(letra) >= 97 and ord(letra) <= 122) or ord(letra) == 164 or ord(letra) == 241:
            minuscula = True
    return minuscula


def guardar_puntaje (nombre:str, puntos:int, archivo:str = "Tabla_de_puntajes.csv"):

    with open(archivo, "a") as archivo:
        archivo.write(f"{nombre} ----> {puntos}\n")
        archivo.close()
    
def mostrar_puntaje(pantalla, fuente, archivo:str = "Tabla_de_puntajes.csv"):

    pantalla.fill((50, 118, 80))
    nombres = []
    puntos = []

    try:
        with open(archivo, "r") as archivo:
            for linea in archivo:
                
                partes = linea.split("---->")
                nombre = partes[0]
                puntaje = int(partes[1])
                nombres.append(nombre)
                puntos.append(puntaje)

        if len(puntos) == 0:
            texto = fuente.render("No hay puntajes aun", True, (255,255,255))
            pantalla.blit(texto, (300, 200))
        else: 
            ordenar_puntajes_burbuja(nombres,puntos)

            #print("---Tabla ordenada---\n")
            y = 150
            for i in range(len(nombres)):
                texto = fuente.render(f"{nombres[i]} ----> {puntos[i]}", True, (255,255,255))
                pantalla.blit(texto, (300, y))
                y += 50
    except FileNotFoundError:
        texto = fuente.render("No hay puntajes aun", True, (255,255,255))
        pantalla.blit(texto, (300, 200))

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
    

def despedida ():

    print("Programa finalizado, Muchas gracias por jugar")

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
        # ORDENAR burbuja con tu función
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
                    if len(nombre) <= 25:
                        nombre += evento.unicode

def jugar_JuegoDeLaVida(pantalla, fondo, fuente, fondo_tablero):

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
    
    boton_menu = pygame.Rect(800, 823, 370, 50)
    texto_menu = fuente.render("VOLVER AL MENU", True, COLOR_TEXTO)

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

        pygame.draw.rect(pantalla, COLOR_BOTONES, boton_menu)
        pantalla.blit(texto_menu, (boton_menu.x + 10, boton_menu.y + 10))

        mostrar_hud_tablero(pantalla, fuente, jugador)
        pygame.display.flip()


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

    pygame.display.flip()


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

def dibujar_boton_menu (pantalla, fuente):

    boton_menu = pygame.Rect(800, 823, 370, 50)
    texto_menu = fuente.render("VOLVER AL MENU", True, COLOR_TEXTO)

    pygame.draw.rect(pantalla, COLOR_BOTONES, boton_menu)
    pantalla.blit(texto_menu, (boton_menu.x + 10, boton_menu.y + 10))

    return boton_menu