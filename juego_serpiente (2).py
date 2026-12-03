import pygame
import random
import sys

# INICIALIZAR PYGAME
pygame.init()

# CONFIGURACION DE LA VENTANA
ANCHO = 600
ALTO = 400
TAMANO = 20
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de la Serpiente")

# COLORES
NEGRO = (0, 0, 0)
VERDE = (0, 220, 70)
ROJO = (240, 50, 50)
BLANCO = (255, 255, 255)
GRIS = (45, 45, 45)

reloj = pygame.time.Clock()
fuente = pygame.font.SysFont("Arial", 25)
fuente_grande = pygame.font.SysFont("Arial", 38)


# MUESTRA UN TEXTO EN LA PANTALLA
def mostrar_texto(texto, tipo_fuente, color, x, y):
    imagen = tipo_fuente.render(texto, True, color)
    pantalla.blit(imagen, (x, y))


# GENERA COMIDA SIN COLOCARLA SOBRE LA SERPIENTE
def generar_comida(serpiente):
    posiciones_libres = []

    for x in range(0, ANCHO, TAMANO):
        for y in range(0, ALTO, TAMANO):
            if [x, y] not in serpiente:
                posiciones_libres.append([x, y])

    # Si no quedan espacios, el jugador ha llenado el tablero
    if len(posiciones_libres) == 0:
        return None

    return random.choice(posiciones_libres)


# DIBUJA EL TABLERO, LA SERPIENTE, LA COMIDA Y EL MARCADOR
def dibujar_juego(serpiente, comida, puntos):
    pantalla.fill(NEGRO)

    # DIBUJAR CUADRICULA
    for x in range(0, ANCHO, TAMANO):
        pygame.draw.line(pantalla, GRIS, (x, 0), (x, ALTO))
    for y in range(0, ALTO, TAMANO):
        pygame.draw.line(pantalla, GRIS, (0, y), (ANCHO, y))

    # DIBUJAR CADA PARTE DE LA SERPIENTE
    for parte in serpiente:
        pygame.draw.rect(pantalla, VERDE,
                         (parte[0], parte[1], TAMANO, TAMANO))

    # DIBUJAR COMIDA SI TODAVIA HAY ESPACIO
    if comida is not None:
        pygame.draw.rect(pantalla, ROJO,
                         (comida[0], comida[1], TAMANO, TAMANO))

    mostrar_texto("Puntos: " + str(puntos), fuente, BLANCO, 10, 10)
    pygame.display.flip()


# PANTALLA FINAL: PERMITE REINICIAR O SALIR
def pantalla_final(puntos, victoria=False):
    esperando = True

    while esperando:
        pantalla.fill(NEGRO)

        if victoria:
            mostrar_texto("¡GANASTE!", fuente_grande, VERDE, 205, 100)
        else:
            mostrar_texto("FIN DEL JUEGO", fuente_grande, ROJO, 175, 100)

        mostrar_texto("Puntuacion: " + str(puntos), fuente, BLANCO, 205, 165)
        mostrar_texto("R = Reiniciar", fuente, BLANCO, 220, 220)
        mostrar_texto("ESC = Salir", fuente, BLANCO, 225, 260)
        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    esperando = False
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


# FUNCION PRINCIPAL DEL JUEGO
def jugar():
    serpiente = [[100, 100], [80, 100], [60, 100]]
    comida = generar_comida(serpiente)
    direccion = (1, 0)  # Empieza moviendose hacia la derecha
    direccion_pendiente = direccion
    puntos = 0
    velocidad = 10
    jugando = True
    victoria = False

    # BUCLE PRINCIPAL
    while jugando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # CONTROLES: W, A, S, D
            if evento.type == pygame.KEYDOWN:
                nueva = direccion_pendiente

                if evento.key == pygame.K_w:
                    nueva = (0, -1)
                elif evento.key == pygame.K_s:
                    nueva = (0, 1)
                elif evento.key == pygame.K_a:
                    nueva = (-1, 0)
                elif evento.key == pygame.K_d:
                    nueva = (1, 0)

                # Impide girar 180 grados y evita varios giros en un mismo paso
                if nueva != direccion and nueva != (-direccion[0], -direccion[1]):
                    if direccion_pendiente == direccion:
                        direccion_pendiente = nueva

        # APLICA EL GIRO ELEGIDO
        direccion = direccion_pendiente

        # CALCULAR LA NUEVA POSICION DE LA CABEZA
        cabeza = serpiente[0].copy()
        cabeza[0] += direccion[0] * TAMANO
        cabeza[1] += direccion[1] * TAMANO

        # COMPROBAR SI LA SERPIENTE COME
        comio = cabeza == comida

        # Si no come, la cola se mueve; por eso se excluye al revisar el choque
        cuerpo_revisado = serpiente if comio else serpiente[:-1]

        # COMPROBAR CHOQUE CON PAREDES O CON EL CUERPO
        if (cabeza[0] < 0 or cabeza[0] >= ANCHO or
                cabeza[1] < 0 or cabeza[1] >= ALTO):
            jugando = False
        elif cabeza in cuerpo_revisado:
            jugando = False
        else:
            serpiente.insert(0, cabeza)

            if comio:
                puntos += 10
                comida = generar_comida(serpiente)

                if comida is None:
                    victoria = True
                    jugando = False

                # Aumenta la velocidad sin superar el limite
                if velocidad < 25:
                    velocidad += 1
            else:
                serpiente.pop()

        dibujar_juego(serpiente, comida, puntos)
        reloj.tick(velocidad)

    pantalla_final(puntos, victoria)


# PERMITE VOLVER A JUGAR
while True:
    jugar()
