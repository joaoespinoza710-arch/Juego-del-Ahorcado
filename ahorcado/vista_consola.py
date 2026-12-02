"""Vista de consola (capa de presentación). PENDIENTE PARA EL PASO 2.

Responsabilidad (Tabla 10 del diseño): mostrar el menú, las instrucciones, la
palabra oculta, las letras usadas, los intentos y el dibujo del ahorcado, y
leer la jugada. No conoce las reglas del juego.

Diagramas relacionados: Mostrar_Instrucciones, Mostrar_Estado,
Dibujar_Ahorcado, Leer_Jugada, Mostrar_Resultado y Preguntar_Jugar_De_Nuevo.
"""


class VistaConsola:
    def mostrar_instrucciones(self):
        raise NotImplementedError("Se implementa en el Paso 2")

    def mostrar_estado(self, resumen):
        raise NotImplementedError("Se implementa en el Paso 2")

    def pedir_jugada(self):
        raise NotImplementedError("Se implementa en el Paso 2")

    def mostrar_resultado(self, gano, palabra, errores, max_errores):
        raise NotImplementedError("Se implementa en el Paso 2")

    def preguntar_jugar_de_nuevo(self):
        raise NotImplementedError("Se implementa en el Paso 2")
