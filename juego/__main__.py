"""Interfaz de consola: python -m juego"""
from .combate import Combate
from .personajes import HEROES, Ogro, Personaje


def elegir(pregunta: str, opciones: set[str]) -> str:
    while (respuesta := input(pregunta).strip()) not in opciones:
        print("Opción no válida:", ", ".join(sorted(opciones)))
    return respuesta


def estado(p: Personaje) -> str:
    llenos = round(20 * p.vida / p.vida_maxima)
    barra = "#" * llenos + "-" * (20 - llenos)
    return f"{p.nombre:<12} [{barra}] {p.vida:>3}/{p.vida_maxima}  energía {p.energia}"


def main() -> None:
    print("=== ARENA ===")
    nombre = input("Tu nombre: ").strip()[:12] or "Héroe"
    for clave, clase in HEROES.items():
        print(f"  {clave}. {clase.__name__} (vida {clase.vida_maxima}, fuerza {clase.fuerza}, defensa {clase.defensa})")
    heroe = HEROES[elegir("Elige tu clase: ", set(HEROES))](nombre)
    combate = Combate(heroe, Ogro("Ogro"))

    while not combate.terminado:
        print("\n" + estado(heroe) + "\n" + estado(combate.enemigo))
        opciones = {"1", "2"} if heroe.puede_usar_especial else {"1"}
        texto = "1. Atacar  2. Especial > " if "2" in opciones else "1. Atacar (sin energía para el especial) > "
        for mensaje in combate.turno(elegir(texto, opciones) == "2"):
            print(" ", mensaje)

    print("\n¡Victoria!" if combate.ganador is heroe else "\nHas caído en la arena.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta la próxima.")
