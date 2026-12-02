"""Juego del Ahorcado en consola.

Paquete organizado en capas con el patrón MVC (ver docs/diseno_unidad1.pdf):

- Presentación (Vista):      vista_consola.VistaConsola           [Paso 2]
- Lógica del juego:          controlador.ControladorJuego         [Paso 2]
                             partida.Partida (Modelo)             [Paso 1: listo]
                             validador.ValidadorEntrada           [Paso 1: listo]
                             gestor_palabras.GestorPalabras       [Paso 2]
- Datos:                     repositorio.RepositorioPalabras      [Paso 2]
"""

__version__ = "1.0.0"
