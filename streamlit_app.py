import pygame
import asyncio

# Tamaño de la caja
ancho = 600
alto = 450

# Propiedades iniciales
diametro = 60
color = (255, 0, 0)

x = 50
y = 50

velocidad_x = 120
velocidad_y = 0

gravedad = 500
friccion = 100
elasticidad = 0.8
activo = True


async def main():
    global x, y, diametro, color
    global velocidad_x, velocidad_y, activo

    pygame.display.init()
    pygame.font.init()

    pantalla = pygame.display.set_mode((ancho, alto + 120))
    pygame.display.set_caption("Simulador de pelotas")

    reloj = pygame.time.Clock()
    fuente = pygame.font.Font(None, 24)

    # Botones de control
    botones = {
        "Pausa": pygame.Rect(10, 490, 100, 30),
        "Reiniciar": pygame.Rect(120, 490, 100, 30),
        "Izquierda": pygame.Rect(230, 490, 110, 30),
        "Derecha": pygame.Rect(350, 490, 100, 30),

        "Rojo": pygame.Rect(10, 530, 70, 30),
        "Azul": pygame.Rect(90, 530, 70, 30),
        "Verde": pygame.Rect(170, 530, 70, 30),

        "Reducir": pygame.Rect(260, 530, 100, 30),
        "Aumentar": pygame.Rect(370, 530, 110, 30)
    }

    abierto = True

    while abierto:
        dt = min(reloj.tick(60) / 1000, 0.05)

        # Detectar clics
        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                abierto = False

            if evento.type == pygame.MOUSEBUTTONDOWN:
                centro_x = x + diametro / 2
                centro_y = y + diametro / 2

                distancia = (
                (evento.pos[0] - centro_x) ** 2
                + (evento.pos[1] - centro_y) ** 2
                ) ** 0.5

                if distancia <= diametro / 2:
                    velocidad_y = -173
                activo = True

                if botones["Pausa"].collidepoint(evento.pos):
                    activo = not activo

                if botones["Reiniciar"].collidepoint(evento.pos):
                    x = 50
                    y = 50
                    velocidad_x = 120
                    velocidad_y = 0
                    activo = True

                # Dirección horizontal
                if botones["Izquierda"].collidepoint(evento.pos):
                    velocidad_x = -abs(velocidad_x) * elasticidad

                if botones["Derecha"].collidepoint(evento.pos):
                    velocidad_x = abs(velocidad_x) * elasticidad

                # Colores
                if botones["Rojo"].collidepoint(evento.pos):
                    color = (255, 0, 0)

                if botones["Azul"].collidepoint(evento.pos):
                    color = (0, 0, 255)

                if botones["Verde"].collidepoint(evento.pos):
                    color = (0, 255, 0)

                # Tamaño
                if botones["Reducir"].collidepoint(evento.pos):
                    diametro = max(30, diametro - 10)

                if botones["Aumentar"].collidepoint(evento.pos):
                    diametro = min(120, diametro + 10)

        # Mantener la pelota dentro de la caja
        x = max(0, min(x, ancho - diametro))
        y = max(0, min(y, alto - diametro))

        # Movimiento
        if activo:
            velocidad_y += gravedad * dt

            x += velocidad_x * dt
            y += velocidad_y * dt

            # Pared derecha
            if x >= ancho - diametro:
                x = ancho - diametro
                velocidad_x = -abs(velocidad_x)

            # Pared izquierda
            if x <= 0:
                x = 0
                velocidad_x = abs(velocidad_x)

           # Suelo
            if y >= alto - diametro:
                y = alto - diametro

                if velocidad_y > 20:
                    velocidad_y = -velocidad_y * elasticidad
                else:
                    velocidad_y = 0

            # Techo
            if y <= 0:
                y = 0
                velocidad_y = abs(velocidad_y)
            # Fricción cuando la pelota está en el suelo
            if y >= alto - diametro and velocidad_y == 0:
                if velocidad_x > 0:
                    velocidad_x = max(0, velocidad_x - friccion * dt)

                elif velocidad_x < 0:
                    velocidad_x = min(0, velocidad_x + friccion * dt)

        # Limpiar pantalla
        pantalla.fill((25, 25, 25))

        # Dibujar caja
        pygame.draw.rect(
            pantalla,
            (100, 100, 100),
            (0, 0, ancho, alto),
            2
        )

        # Dibujar pelota
        radio = diametro / 2

        pygame.draw.circle(
            pantalla,
            color,
            (round(x + radio), round(y + radio)),
            round(radio)
        )

        # Mostrar posición y tamaño
        informacion = fuente.render(
            f"X: {x:.1f}   Y: {y:.1f}   Diametro: {diametro}",
            True,
            (255, 255, 255)
        )

        pantalla.blit(informacion, (10, 456))

        # Dibujar todos los botones
        for nombre, rectangulo in botones.items():

            pygame.draw.rect(
                pantalla,
                (65, 65, 65),
                rectangulo,
                border_radius=5
            )

            texto = fuente.render(
                nombre, True, (255, 255, 255)
            )

            pantalla.blit(
                texto,
                texto.get_rect(center=rectangulo.center)
            )

        pygame.display.flip()

        await asyncio.sleep(0)


asyncio.run(main())
pygame.quit()
