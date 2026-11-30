"""Nivel 2 — Anagramas y diccionarios (solución)."""

from pathlib import Path

RUTA_PALABRAS = Path(__file__).resolve().parent.parent / "inputs" / "palabras.txt"


def agrupar_anagramas(palabras: list[str]) -> list[list[str]]:
    """Agrupa las palabras que son anagramas entre sí.

    No distingue mayúsculas de minúsculas y conserva la forma original de cada
    palabra en el resultado. El orden de los grupos y de las palabras dentro
    de cada grupo no es importante.
    """
    grupos: dict[tuple[str, ...], list[str]] = {}
    for palabra in palabras:
        clave = tuple(sorted(palabra.lower()))
        grupos.setdefault(clave, []).append(palabra)
    return list(grupos.values())


def leer_palabras(ruta: str) -> list[str]:
    """Lee un archivo con una palabra por línea.

    Devuelve las palabras sin espacios al principio o al final e ignora las
    líneas vacías.
    """
    with open(ruta, encoding="utf-8") as archivo:
        return [linea.strip() for linea in archivo if linea.strip()]


if __name__ == "__main__":
    palabras = leer_palabras(str(RUTA_PALABRAS))
    grupos = agrupar_anagramas(palabras)
    print(f"Palabras leídas: {len(palabras)}")
    print("Grupos de anagramas:")
    for grupo in grupos:
        print("  " + ", ".join(grupo))
