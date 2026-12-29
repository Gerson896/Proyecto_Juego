import unittest
from random import Random

from juego.combate import Combate
from juego.personajes import HEROES, Arquero, Guerrero, Mago, Ogro, Personaje


class PersonajesTest(unittest.TestCase):
    def test_la_clase_base_es_abstracta(self):
        with self.assertRaises(TypeError):
            Personaje("Nadie")

    def test_la_defensa_reduce_el_dano_hasta_un_minimo(self):
        guerrero = Guerrero("Ana")
        self.assertEqual(guerrero.recibir_dano(20), 14)
        self.assertEqual(guerrero.recibir_dano(1), 1)

    def test_la_vida_no_baja_de_cero_ni_supera_el_maximo(self):
        mago = Mago("Leo")
        mago.recibir_dano(999)
        self.assertEqual((mago.vida, mago.vivo), (0, False))
        mago.curar(999)
        self.assertEqual(mago.vida, mago.vida_maxima)

    def test_la_vida_no_se_puede_asignar_desde_fuera(self):
        with self.assertRaises(AttributeError):
            Guerrero("Ana").vida = 999

    def test_cada_clase_tiene_su_propio_especial(self):
        textos = {clase("X", Random(1)).usar_especial(Ogro("O")) for clase in (Guerrero, Mago, Arquero)}
        self.assertEqual(len(textos), 3)

    def test_el_especial_exige_energia(self):
        guerrero = Guerrero("Ana")
        guerrero.usar_especial(Ogro("O"))
        with self.assertRaises(ValueError):
            guerrero.usar_especial(Ogro("O"))


class CombateTest(unittest.TestCase):
    def test_siempre_hay_un_ganador(self):
        for clase in HEROES.values():
            for semilla in range(50):
                azar = Random(semilla)
                combate = Combate(clase("Héroe", azar), Ogro("Ogro", azar))
                while not combate.terminado:
                    combate.turno(combate.heroe.puede_usar_especial)
                self.assertTrue(combate.ganador.vivo)

    def test_no_se_juega_un_combate_terminado(self):
        combate = Combate(Guerrero("Ana"), Ogro("O"))
        combate.enemigo.recibir_dano(999)
        self.assertIs(combate.ganador, combate.heroe)
        with self.assertRaises(ValueError):
            combate.turno()


if __name__ == "__main__":
    unittest.main()
