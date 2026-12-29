<p align="center"><picture><source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="docs/banner-light-mobile.svg"><source media="(max-width: 767px)" srcset="docs/banner-dark-mobile.svg"><source media="(prefers-color-scheme: light)" srcset="docs/banner-light.svg"><img src="docs/banner-dark.svg" width="100%" alt="Arena: Combate por turnos para practicar programación orientada a objetos."></picture></p>

Juego de consola en Python, sin dependencias. Eliges una clase de héroe y te enfrentas a un ogro que se enfurece cuando le queda poca vida.

```text
Gerson       [###############-----]  88/115  energía 3
Ogro         [##########----------]  58/120  energía 2
1. Atacar  2. Especial >
```

## Jugar

Necesitas Python 3.10 o superior.

```bash
git clone https://github.com/Gerson896/Proyecto_Juego.git
cd Proyecto_Juego
python -m juego
```

| Clase | Vida | Fuerza | Defensa | Especial |
|---|---|---|---|---|
| Guerrero | 105 | 16 | 6 | Golpe con el doble de fuerza |
| Mago | 115 | 19 | 3 | Causa daño y recupera vida |
| Arquero | 95 | 16 | 5 | Tres flechas seguidas |

El especial gasta 2 de energía; cada ataque normal recupera 1.

## Diseño

```mermaid
classDiagram
    class Personaje {
        <<abstract>>
        +nombre
        +energia
        -vida
        +atacar(rival)
        +usar_especial(rival)
        +recibir_dano(cantidad)
        +curar(cantidad)
        #_especial(rival)*
    }
    class Combate {
        +heroe
        +enemigo
        +ganador
        +turno(usar_especial)
    }
    Personaje <|-- Guerrero
    Personaje <|-- Mago
    Personaje <|-- Arquero
    Personaje <|-- Ogro
    Combate o-- Personaje
```

| Concepto | Dónde verlo |
|---|---|
| Abstracción | `Personaje` no se puede crear directamente |
| Herencia | Las cuatro clases reutilizan vida, energía y ataque |
| Polimorfismo | `Combate` usa el mismo método y cada clase responde a su manera |
| Encapsulamiento | La vida solo cambia al recibir daño o curarse |

## Pruebas

```bash
python -m unittest
```

## Estructura

```text
├── juego/
│   ├── personajes.py   Clases del juego
│   ├── combate.py      Reglas, sin entrada ni salida
│   └── __main__.py     Interfaz de consola
└── tests/
```

---

<p align="center"><a href="https://github.com/Gerson896">Gerson Chamorro</a> · <a href="https://gerson-chamorro-portfolio.web.app/">Portafolio</a></p>
