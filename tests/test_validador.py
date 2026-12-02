"""Pruebas del Validador de entradas (CU-06)."""
import unittest

from ahorcado.validador import (TIPO_INVALIDA, TIPO_LETRA, TIPO_PALABRA, ValidadorEntrada,
                                normalizar)


class PruebasNormalizar(unittest.TestCase):
    def test_pasa_a_mayusculas_y_quita_espacios(self):
        self.assertEqual(normalizar("  gato "), "GATO")

    def test_quita_tildes_y_dieresis(self):
        self.assertEqual(normalizar("ratón"), "RATON")
        self.assertEqual(normalizar("PINGÜINO"), "PINGUINO")
        self.assertEqual(normalizar("áéíóú"), "AEIOU")

    def test_conserva_la_enie(self):
        self.assertEqual(normalizar("ñandú"), "ÑANDU")
        self.assertEqual(normalizar("España"), "ESPAÑA")


class PruebasValidador(unittest.TestCase):
    def setUp(self):
        self.validador = ValidadorEntrada()

    def test_letra_valida(self):
        r = self.validador.validar("a")
        self.assertTrue(r.valida)
        self.assertEqual((r.tipo, r.jugada), (TIPO_LETRA, "A"))

    def test_letra_con_tilde_cuenta_como_la_misma(self):
        r = self.validador.validar("Á")
        self.assertEqual((r.valida, r.jugada), (True, "A"))

    def test_enie_es_valida(self):
        r = self.validador.validar("ñ")
        self.assertEqual((r.valida, r.tipo, r.jugada), (True, TIPO_LETRA, "Ñ"))

    def test_palabra_valida(self):
        r = self.validador.validar(" Melón ")
        self.assertEqual((r.valida, r.tipo, r.jugada), (True, TIPO_PALABRA, "MELON"))

    def test_entrada_vacia_no_es_valida(self):
        r = self.validador.validar("   ")
        self.assertFalse(r.valida)
        self.assertEqual(r.tipo, TIPO_INVALIDA)
        self.assertIn("No escribiste nada", r.mensaje)

    def test_numeros_y_simbolos_no_son_validos(self):
        for texto in ("5", "#", "a1", "ga-to", "?!"):
            with self.subTest(texto=texto):
                r = self.validador.validar(texto)
                self.assertFalse(r.valida)
                self.assertIn("solo letras", r.mensaje)

    def test_letra_repetida_no_es_valida(self):
        r = self.validador.validar("e", letras_usadas=["A", "E"])
        self.assertFalse(r.valida)
        self.assertIn("Ya usaste la letra E", r.mensaje)

    def test_palabra_repetida_no_es_valida(self):
        r = self.validador.validar("perro", palabras_intentadas=["PERRO"])
        self.assertFalse(r.valida)
        self.assertIn("Ya intentaste la palabra PERRO", r.mensaje)


if __name__ == "__main__":
    unittest.main()
