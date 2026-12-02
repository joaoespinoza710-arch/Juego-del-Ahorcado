"""Validador de entradas (CU-06).

Revisa que la jugada sea una letra del alfabeto español (incluida la Ñ) o una
palabra formada solo por letras, y que no se haya usado antes. Mayúsculas,
minúsculas y tildes cuentan como lo mismo (regla 4 del juego).

Diagrama relacionado: subdiagramas Validar_Jugada, Normalizar_Jugada,
Quitar_Tildes y Buscar_Palabra_Repetida de diagramas/Ahorcado.rap.
"""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from typing import Iterable

# Alfabeto válido: las 26 letras de la A a la Z más la Ñ.
LETRAS_VALIDAS = frozenset("ABCDEFGHIJKLMNÑOPQRSTUVWXYZ")

# Tipos de jugada que devuelve el validador.
TIPO_LETRA = "letra"
TIPO_PALABRA = "palabra"
TIPO_INVALIDA = "invalida"


def normalizar(texto: str) -> str:
    """Devuelve el texto en MAYÚSCULAS, sin tildes, sin diéresis y sin espacios.

    La Ñ se conserva porque en español es una letra distinta de la N.
    Ejemplos: "  ratón " -> "RATON", "pingüino" -> "PINGUINO", "ñandú" -> "ÑANDU".
    """
    resultado = []
    for caracter in texto.upper():
        if caracter.isspace():
            continue                      # se ignoran los espacios (igual que en RAPTOR)
        if caracter == "Ñ":
            resultado.append("Ñ")         # la Ñ no se toca
            continue
        # NFD separa la letra base de su tilde: "Á" -> "A" + "´".
        # Luego se descartan las marcas diacríticas (categoría Unicode "Mn").
        descompuesto = unicodedata.normalize("NFD", caracter)
        resultado.append("".join(c for c in descompuesto if unicodedata.category(c) != "Mn"))
    return "".join(resultado)


def es_texto_de_letras(texto: str) -> bool:
    """True si el texto (ya normalizado) no está vacío y todos sus caracteres son letras."""
    return len(texto) > 0 and all(caracter in LETRAS_VALIDAS for caracter in texto)


@dataclass(frozen=True)
class ResultadoValidacion:
    """Resultado de validar una jugada.

    valida:  True si la jugada se puede procesar.
    tipo:    TIPO_LETRA, TIPO_PALABRA o TIPO_INVALIDA.
    jugada:  la jugada ya normalizada (por ejemplo "A" o "PERRO").
    mensaje: explicación para el jugador cuando la jugada no es válida.
    """

    valida: bool
    tipo: str
    jugada: str
    mensaje: str = ""


class ValidadorEntrada:
    """Comprueba que la jugada sea válida y no repetida, sin penalizar al jugador."""

    def validar(
        self,
        texto: str,
        letras_usadas: Iterable[str] = (),
        palabras_intentadas: Iterable[str] = (),
    ) -> ResultadoValidacion:
        jugada = normalizar(texto)

        # 1) Entrada vacía.
        if jugada == "":
            return self._invalida(jugada, "No escribiste nada. Escribe una letra.")

        # 2) Solo se aceptan letras (ni números ni símbolos).
        if not es_texto_de_letras(jugada):
            return self._invalida(
                jugada, "Entrada no válida: usa solo letras (sin números ni símbolos)."
            )

        # 3) Una sola letra: no debe estar repetida.
        if len(jugada) == 1:
            if jugada in set(letras_usadas):
                return self._invalida(jugada, f"Ya usaste la letra {jugada}. Prueba con otra.")
            return ResultadoValidacion(True, TIPO_LETRA, jugada)

        # 4) Varias letras: es un intento de palabra completa; tampoco debe repetirse.
        if jugada in set(palabras_intentadas):
            return self._invalida(jugada, f"Ya intentaste la palabra {jugada}. Prueba con otra.")
        return ResultadoValidacion(True, TIPO_PALABRA, jugada)

    @staticmethod
    def _invalida(jugada: str, mensaje: str) -> ResultadoValidacion:
        return ResultadoValidacion(False, TIPO_INVALIDA, jugada, mensaje)
