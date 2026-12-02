"""Gestor de palabras (capa de lógica). PENDIENTE PARA EL PASO 2.

Responsabilidad (Tabla 10 del diseño): elegir al azar la palabra secreta según
la categoría y la dificultad (CU-02 y CU-03), pidiéndole las palabras al
Repositorio.

Diagramas relacionados: Seleccionar_Palabra y Extraer_Palabra.
"""


class GestorPalabras:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def categorias(self):
        """Devolverá las categorías disponibles en el banco."""
        raise NotImplementedError("Se implementa en el Paso 2")

    def elegir_palabra(self, categoria=None, dificultad=None):
        """Devolverá una palabra al azar que cumpla los filtros."""
        raise NotImplementedError("Se implementa en el Paso 2")
