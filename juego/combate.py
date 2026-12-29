"""Reglas del combate, sin entrada ni salida para poder probarlas."""
from .personajes import Personaje


class Combate:
    def __init__(self, heroe: Personaje, enemigo: Personaje):
        self.heroe = heroe
        self.enemigo = enemigo

    @property
    def terminado(self) -> bool:
        return not (self.heroe.vivo and self.enemigo.vivo)

    @property
    def ganador(self) -> Personaje | None:
        if not self.terminado:
            return None
        return self.heroe if self.heroe.vivo else self.enemigo

    def turno(self, usar_especial: bool = False) -> list[str]:
        """Juega el turno del héroe y la respuesta del enemigo."""
        if self.terminado:
            raise ValueError("El combate ya terminó")
        mensajes = [self._actuar(self.heroe, self.enemigo, usar_especial)]
        if self.enemigo.vivo:
            especial = self.enemigo.puede_usar_especial and self.enemigo.azar.random() < 0.4
            mensajes.append(self._actuar(self.enemigo, self.heroe, especial))
        return mensajes

    @staticmethod
    def _actuar(actor: Personaje, rival: Personaje, especial: bool) -> str:
        return actor.usar_especial(rival) if especial else actor.atacar(rival)
