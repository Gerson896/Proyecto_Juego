"""Jerarquía de personajes: aquí viven la herencia y el polimorfismo."""
from abc import ABC, abstractmethod
from random import Random


class Personaje(ABC):
    """Base común. Cada subclase decide cómo es su habilidad especial."""

    vida_maxima = 100
    fuerza = 15
    defensa = 5
    energia_maxima = 3
    costo_especial = 2

    def __init__(self, nombre: str, azar: Random | None = None):
        self.nombre = nombre
        self.azar = azar or Random()
        self.energia = self.energia_maxima
        self.__vida = self.vida_maxima  # encapsulada: solo cambia con daño o curación

    @property
    def vida(self) -> int:
        return self.__vida

    @property
    def vivo(self) -> bool:
        return self.__vida > 0

    @property
    def puede_usar_especial(self) -> bool:
        return self.energia >= self.costo_especial

    def recibir_dano(self, cantidad: int) -> int:
        """Aplica la defensa y devuelve el daño real (como mínimo, 1)."""
        dano = min(self.__vida, max(1, cantidad - self.defensa))
        self.__vida -= dano
        return dano

    def curar(self, cantidad: int) -> int:
        antes = self.__vida
        self.__vida = min(self.vida_maxima, antes + cantidad)
        return self.__vida - antes

    def descansar(self) -> None:
        self.energia = min(self.energia_maxima, self.energia + 1)

    def atacar(self, rival: "Personaje") -> str:
        dano = rival.recibir_dano(self.fuerza + self.azar.randint(0, 6))
        self.descansar()
        return f"{self.nombre} ataca y causa {dano} de daño."

    def usar_especial(self, rival: "Personaje") -> str:
        if not self.puede_usar_especial:
            raise ValueError(f"{self.nombre} no tiene energía suficiente")
        self.energia -= self.costo_especial
        return self._especial(rival)

    @abstractmethod
    def _especial(self, rival: "Personaje") -> str:
        """Habilidad propia de cada clase."""


class Guerrero(Personaje):
    vida_maxima = 105
    fuerza = 16
    defensa = 6

    def _especial(self, rival: Personaje) -> str:
        dano = rival.recibir_dano(self.fuerza * 2)
        return f"{self.nombre} descarga un golpe demoledor: {dano} de daño."


class Mago(Personaje):
    vida_maxima = 115
    fuerza = 19
    defensa = 3
    energia_maxima = 5

    def _especial(self, rival: Personaje) -> str:
        dano = rival.recibir_dano(26)
        vida = self.curar(12)
        return f"{self.nombre} drena energía: {dano} de daño y recupera {vida} de vida."


class Arquero(Personaje):
    vida_maxima = 95
    fuerza = 16
    energia_maxima = 4

    def _especial(self, rival: Personaje) -> str:
        dano = sum(rival.recibir_dano(self.azar.randint(12, 18)) for _ in range(3))
        return f"{self.nombre} dispara tres flechas: {dano} de daño."


class Ogro(Personaje):
    """Enemigo que se enfurece: su ataque normal mejora con poca vida."""

    vida_maxima = 120
    fuerza = 19
    defensa = 4

    def atacar(self, rival: Personaje) -> str:
        texto = super().atacar(rival)
        if self.vida < self.vida_maxima // 3 and rival.vivo:
            extra = rival.recibir_dano(10)
            texto += f" ¡Está furioso! Añade {extra}."
        return texto

    def _especial(self, rival: Personaje) -> str:
        dano = rival.recibir_dano(self.fuerza + 14)
        return f"{self.nombre} aplasta el suelo: {dano} de daño."


HEROES: dict[str, type[Personaje]] = {"1": Guerrero, "2": Mago, "3": Arquero}
