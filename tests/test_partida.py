"""Pruebas del Modelo de la partida (CU-01, CU-04, CU-05, CU-07, CU-08)."""
import unittest

from ahorcado.partida import GANADA, MAX_ERRORES, PERDIDA, Partida


class PruebasPartida(unittest.TestCase):
    def test_estado_inicial(self):
        p = Partida("gato", "Animales", "Fácil")
        self.assertEqual(p.palabra_oculta(), "_ _ _ _")
        self.assertEqual(p.errores, 0)
        self.assertEqual(p.intentos_restantes, MAX_ERRORES)
        self.assertEqual(p.letras_usadas, [])
        self.assertFalse(p.terminada)

    def test_acierto_revela_todas_las_posiciones(self):
        p = Partida("BANANA")
        self.assertTrue(p.adivinar_letra("a"))
        self.assertEqual(p.palabra_oculta(), "_ A _ A _ A")
        self.assertEqual(p.errores, 0)

    def test_fallo_suma_un_error(self):
        p = Partida("GATO")
        self.assertFalse(p.adivinar_letra("z"))
        self.assertEqual(p.errores, 1)
        self.assertEqual(p.intentos_restantes, MAX_ERRORES - 1)
        self.assertEqual(p.letras_usadas, ["Z"])

    def test_gana_al_descubrir_todas_las_letras(self):
        p = Partida("LORO")
        for letra in "LOR":
            p.adivinar_letra(letra)
        self.assertEqual(p.estado, GANADA)
        self.assertTrue(p.gano)
        self.assertEqual(p.palabra_oculta(), "L O R O")

    def test_pierde_con_seis_errores(self):
        p = Partida("GATO")
        for letra in "BCDEFH":
            p.adivinar_letra(letra)
        self.assertEqual(p.estado, PERDIDA)
        self.assertTrue(p.perdio)
        self.assertEqual(p.intentos_restantes, 0)

    def test_arriesgar_palabra_correcta_gana(self):
        p = Partida("MELÓN")
        self.assertTrue(p.arriesgar_palabra("melon"))
        self.assertTrue(p.gano)
        self.assertEqual(p.palabra_oculta(), "M E L Ó N")

    def test_arriesgar_palabra_incorrecta_suma_error(self):
        p = Partida("GATO")
        self.assertFalse(p.arriesgar_palabra("PATO"))
        self.assertEqual(p.errores, 1)
        self.assertEqual(p.palabras_falladas, ["PATO"])
        self.assertFalse(p.terminada)

    def test_letras_con_tilde_se_muestran_como_en_el_banco(self):
        p = Partida("MELÓN")
        p.adivinar_letra("o")
        self.assertEqual(p.palabra_oculta(), "_ _ _ Ó _")

    def test_enie_y_ene_son_letras_distintas(self):
        p = Partida("PIÑA")
        self.assertFalse(p.adivinar_letra("N"))
        self.assertTrue(p.adivinar_letra("Ñ"))
        self.assertEqual(p.palabra_oculta(), "_ _ Ñ _")

    def test_no_se_puede_jugar_una_partida_terminada(self):
        p = Partida("UVA")
        p.arriesgar_palabra("UVA")
        with self.assertRaises(ValueError):
            p.adivinar_letra("X")

    def test_letra_repetida_lanza_error(self):
        p = Partida("GATO")
        p.adivinar_letra("A")
        with self.assertRaises(ValueError):
            p.adivinar_letra("a")

    def test_palabra_secreta_invalida(self):
        for texto in ("", "GA TO", "R2D2"):
            with self.subTest(texto=texto):
                with self.assertRaises(ValueError):
                    Partida(texto)


if __name__ == "__main__":
    unittest.main()
