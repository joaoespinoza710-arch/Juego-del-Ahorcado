"""Controlador del juego (rol Controlador del MVC). PENDIENTE PARA EL PASO 2.

Responsabilidad (Tabla 10 del diseño): coordinar el flujo de la partida.
Recibe las jugadas de la Vista, usa el Validador, el Modelo (Partida) y el
Gestor de palabras, y le devuelve a la Vista el estado a mostrar.

Diagramas relacionados: main y Procesar_Turno. Mientras tanto, main.py tiene
una demo que recorre el mismo ciclo de juego con el Modelo y el Validador.
"""


class ControladorJuego:
    def __init__(self, vista, gestor, validador=None):
        self.vista = vista
        self.gestor = gestor
        self.validador = validador

    def ejecutar(self):
        """Ciclo principal: partidas hasta que el jugador no quiera seguir."""
        raise NotImplementedError("Se implementa en el Paso 2")

    def jugar_partida(self, categoria, dificultad):
        """Ciclo de juego de la Figura 2."""
        raise NotImplementedError("Se implementa en el Paso 2")
