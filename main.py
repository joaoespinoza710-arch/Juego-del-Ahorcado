"""Avance del Paso 1: demo en consola del Modelo (Partida) y del Validador.

Uso:
    python main.py

Todavía no usa la Vista ni el Controlador (se implementan en el Paso 2), pero
recorre el mismo ciclo de juego de la Figura 2 del diseño: mostrar estado,
leer la jugada, validarla, procesarla y comprobar si la partida terminó.
"""
import random

from ahorcado.partida import Partida
from ahorcado.validador import TIPO_LETRA, ValidadorEntrada

# Lista corta solo para la demo; en el Paso 2 las palabras vendrán de datos/palabras.txt.
PALABRAS_DEMO = ["GATO", "PERRO", "MELÓN", "PIÑA", "ECUADOR", "PINGÜINO", "ELEFANTE"]


def jugar_demo() -> None:
    partida = Partida(random.choice(PALABRAS_DEMO))
    validador = ValidadorEntrada()
    print("JUEGO DEL AHORCADO - avance del Paso 1 (demo)")
    print(f"La palabra secreta tiene {len(partida.palabra)} letras. "
          f"Tienes {partida.max_errores} intentos.")

    # Ciclo de juego: se repite hasta que haya victoria o derrota.
    while not partida.terminada:
        print()
        print("Palabra:", partida.palabra_oculta())
        print("Letras usadas:", " ".join(partida.letras_usadas) or "(ninguna)")
        print("Intentos restantes:", partida.intentos_restantes)
        texto = input("Escribe una letra o la palabra completa: ")

        # CU-06: si la entrada no es válida se avisa y se vuelve a pedir, sin sumar error.
        resultado = validador.validar(texto, partida.letras_usadas, partida.palabras_falladas)
        if not resultado.valida:
            print(resultado.mensaje)
            continue

        # CU-04 (una letra) o CU-05 (palabra completa).
        if resultado.tipo == TIPO_LETRA:
            acierto = partida.adivinar_letra(resultado.jugada)
        else:
            acierto = partida.arriesgar_palabra(resultado.jugada)

        if acierto:
            print("¡Bien!")
        else:
            print(f"No es correcto. Errores: {partida.errores} de {partida.max_errores}.")

    # CU-07: resultado final.
    if partida.gano:
        print(f"\n¡GANASTE! La palabra era {partida.palabra}.")
    else:
        print(f"\nPERDISTE. La palabra secreta era {partida.palabra}.")


if __name__ == "__main__":
    try:
        jugar_demo()
    except (KeyboardInterrupt, EOFError):
        print("\nDemo cerrada.")
