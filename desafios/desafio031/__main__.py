# Crie uma classe que represente um retângulo pelas suas medidas e área.
"""
# _base
# _altura
# _area
+ @base
+ @altura
+ @medidas
+ @area
"""

from rich import print
from classes031 import Retangulo

def main():

    r = Retangulo()

    try:
        r.base = 12
        r.altura = 7
        r.medidas = (3, 9)

    except (TypeError, ValueError) as e:
        print(f"[red]Erro: {type(e).__name__}: {e}[/]")

    print(r.medidas)


if __name__ == "__main__":
    main()