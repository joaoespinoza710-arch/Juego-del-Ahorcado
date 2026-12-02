"""Modelo de la partida (rol Modelo del patrón MVC).

Guarda el estado de una partida (palabra secreta, letras usadas, errores y
resultado) y aplica las reglas del juego. No lee del teclado ni imprime nada:
por eso se puede probar sin interfaz (tests/test_partida.py).

Diagramas relacionados: Iniciar_Partida (CU-01), Procesar_Letra (CU-04),
Arriesgar_Palabra (CU-05), Evaluar_Fin (CU-07) y Mostrar_Estado (CU-08).
"""
from __future__ import annotations

import unicodedata

from .validador import es_texto_de_letras, normalizar

MAX_ERRORES = 6  # cabeza, tronco, brazo izq., brazo der., pierna izq., pierna der.

EN_CURSO = "EN CURSO"
GANADA = "GANADA"
PERDIDA = "PERDIDA"


class Partida:
    """Una partida del Ahorcado con una palabra secreta."""

    def __init__(self, palabra: str, categoria: str = "", dificultad: str = "",
                 max_errores: int = MAX_ERRORES) -> None:
        # Se guarda la palabra tal como se mostrará (con tildes) y su forma
        # normalizada, que es la que se usa para comparar.
        self.palabra = unicodedata.normalize("NFC", palabra.strip().upper())
        self.palabra_normalizada = normalizar(palabra)
        if not es_texto_de_letras(self.palabra_normalizada):
            raise ValueError(f"La palabra secreta solo puede tener letras: {palabra!r}")
        if len(self.palabra) != len(self.palabra_normalizada):
            raise ValueError(f"La palabra secreta no puede tener espacios: {palabra!r}")

        self.categoria = categoria
        self.dificultad = dificultad
        self.max_errores = max_errores

        # Estado inicial (CU-01): sin errores y sin letras usadas.
        self.errores = 0
        self.letras_usadas: list[str] = []        # en el orden en que se jugaron
        self.letras_acertadas: set[str] = set()
        self.palabras_falladas: list[str] = []
        self.estado = EN_CURSO

    # ------------------------------------------------------------------
    # Consultas
    # ------------------------------------------------------------------
    @property
    def intentos_restantes(self) -> int:
        return self.max_errores - self.errores

    @property
    def terminada(self) -> bool:
        return self.estado != EN_CURSO

    @property
    def gano(self) -> bool:
        return self.estado == GANADA

    @property
    def perdio(self) -> bool:
        return self.estado == PERDIDA

    def palabra_descubierta(self) -> bool:
        """True cuando todas las letras de la palabra ya fueron acertadas."""
        return all(letra in self.letras_acertadas for letra in self.palabra_normalizada)

    def palabra_oculta(self) -> str:
        """Devuelve la palabra con un guion bajo por cada letra no descubierta.

        Las letras descubiertas se muestran como están escritas en el banco
        (con tilde si la tienen): con "MELÓN" y la O acertada -> "_ _ _ Ó _".
        """
        partes = []
        for original, comparable in zip(self.palabra, self.palabra_normalizada):
            partes.append(original if comparable in self.letras_acertadas else "_")
        return " ".join(partes)

    # ------------------------------------------------------------------
    # Jugadas
    # ------------------------------------------------------------------
    def adivinar_letra(self, letra: str) -> bool:
        """Registra una letra (CU-04). Devuelve True si está en la palabra.

        Se espera una letra ya validada por ValidadorEntrada; aun así se
        revisa aquí para que el Modelo nunca quede en un estado incorrecto.
        """
        self._verificar_en_curso()
        letra = normalizar(letra)
        if len(letra) != 1 or not es_texto_de_letras(letra):
            raise ValueError(f"Se esperaba una sola letra y llegó {letra!r}")
        if letra in self.letras_usadas:
            raise ValueError(f"La letra {letra} ya fue usada")

        self.letras_usadas.append(letra)
        if letra in self.palabra_normalizada:
            # Acierto: al guardarla en letras_acertadas aparece en TODAS sus posiciones.
            self.letras_acertadas.add(letra)
            acierto = True
        else:
            # Fallo: suma un error (se dibuja la siguiente parte del ahorcado).
            self.errores += 1
            acierto = False
        self._actualizar_estado()
        return acierto

    def arriesgar_palabra(self, intento: str) -> bool:
        """Intento de palabra completa (CU-05). Si falla, suma un error."""
        self._verificar_en_curso()
        intento = normalizar(intento)
        if intento == self.palabra_normalizada:
            # Se revelan todas las letras y la partida se gana.
            self.letras_acertadas.update(self.palabra_normalizada)
            acierto = True
        else:
            self.errores += 1
            self.palabras_falladas.append(intento)
            acierto = False
        self._actualizar_estado()
        return acierto

    # ------------------------------------------------------------------
    # Reglas internas
    # ------------------------------------------------------------------
    def _actualizar_estado(self) -> None:
        """Evalúa el fin de la partida (CU-07): primero victoria, luego derrota."""
        if self.palabra_descubierta():
            self.estado = GANADA
        elif self.errores >= self.max_errores:
            self.estado = PERDIDA

    def _verificar_en_curso(self) -> None:
        if self.terminada:
            raise ValueError("La partida ya terminó; inicia una nueva.")
