"""Nivel 2 — Anagramas y diccionarios.

Dos palabras son anagramas si contienen exactamente las mismas letras, aunque
estén en distinto orden. Por ejemplo: ``amor``, ``roma``, ``ramo`` y ``mora``.

Dada una lista de palabras devuelve una lista de listas que agrupe en cada celda
las palabras que sean anagramas. 

Ejemplos
--------
>>> agrupar_anagramas(["eat", "tea", "tan", "ate", "nat", "bat"])
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]

>>> leer_palabras("inputs/palabras.txt")[:3]
['eat', 'tea', 'ate']
"""

from pathlib import Path

RUTA_PALABRAS = Path(__file__).resolve().parent.parent / "inputs" / "palabras.txt"


def agrupar_anagramas(palabras: list[str]) -> list[list[str]]:
    """Agrupa las palabras que son anagramas entre sí.

    No distingue mayúsculas de minúsculas y conserva la forma original de cada
    palabra en el resultado. El orden de los grupos y de las palabras dentro
    de cada grupo no es importante.
    """
    raise NotImplementedError("¡Tu código va aquí!")


def leer_palabras(ruta: str) -> list[str]:
    """Lee un archivo con una palabra por línea.

    Devuelve las palabras sin espacios al principio o al final e ignora las
    líneas vacías.
    """
    raise NotImplementedError("¡Tu código va aquí!")


if __name__ == "__main__":
    palabras = leer_palabras(str(RUTA_PALABRAS))
    grupos = agrupar_anagramas(palabras)
    print(f"Palabras leídas: {len(palabras)}")
    print("Grupos de anagramas:")
    for grupo in grupos:
        print("  " + ", ".join(grupo))


# -----------------------------------------------------------------------------
# Pistas
# -----------------------------------------------------------------------------
# - Usa un diccionario dict[clave, list[str]] para agrupar palabras.
# - tuple(sorted(palabra.lower())) puede servir como clave: las palabras
#   anagramas producen exactamente la misma tupla.
# - dict.setdefault(clave, []).append(palabra) es una forma cómoda de crear y
#   reutilizar la lista de cada grupo.
# - Para leer el archivo, usa with open(ruta, encoding="utf-8") as archivo:
