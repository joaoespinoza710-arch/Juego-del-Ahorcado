"""Repositorio de palabras (capa de datos). PENDIENTE PARA EL PASO 2.

Responsabilidad (Tabla 10 del diseño): leer el banco de palabras desde
datos/palabras.txt (formato palabra;categoría;dificultad), entregar las
palabras válidas y usar una lista de respaldo si el archivo falla
(CU-01, flujo alternativo A1).
"""


class RepositorioPalabras:
    def __init__(self, ruta_archivo=None):
        self.ruta = ruta_archivo

    def cargar(self):
        """Devolverá la lista de palabras del archivo o la lista de respaldo."""
        raise NotImplementedError("Se implementa en el Paso 2")
