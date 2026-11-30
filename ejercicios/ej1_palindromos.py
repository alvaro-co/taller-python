"""Nivel 1 — Palíndromos y lectura de ficheros.

Un palíndromo es una palabra o frase que se lee igual de izquierda a derecha
que de derecha a izquierda, ignorando espacios, signos de puntuación y
mayúsculas.
Dado una cadena por ejemplo: ``"Anita lava la tina"``, devuelve
True si la cadena es palindroma False si no, en este caso lo es.

Más Ejemplos
--------
>>> es_palindromo("A man, a plan, a canal: Panama")
True

>>> es_palindromo("Hola, mundo")
False

>>> contar_palindromos_archivo("inputs/frases.txt")
8
"""

from pathlib import Path

RUTA_FRASES = Path(__file__).resolve().parent.parent / "inputs" / "frases.txt"


def es_palindromo(texto: str) -> bool:
    """Indica si ``texto`` es un palíndromo.

    Solo se consideran caracteres alfanuméricos y no se distingue entre
    mayúsculas y minúsculas. Un texto vacío (o sin caracteres alfanuméricos)
    se considera palíndromo.
    """
    raise NotImplementedError("¡Tu código va aquí!")


def contar_palindromos_archivo(ruta: str) -> int:
    """Cuenta las líneas palíndromas de un archivo de texto.

    Ignora las líneas vacías o formadas solo por espacios. Si el archivo no
    existe, devuelve 0.
    """
    raise NotImplementedError("¡Tu código va aquí!")


if __name__ == "__main__":
    frase = "Anita lava la tina"
    print(f"¿'{frase}' es un palíndromo? {es_palindromo(frase)}")
    print(
        "Palíndromos encontrados en "
        f"{RUTA_FRASES.name}: {contar_palindromos_archivo(str(RUTA_FRASES))}"
    )


# -----------------------------------------------------------------------------
# Pistas
# -----------------------------------------------------------------------------
# - caracter.isalnum() indica si un carácter es una letra o un número.
# - Una list comprehension puede quedarse solo con los caracteres válidos.
# - El slicing [::-1] invierte una lista o un string.
# - Abre el archivo con with open(ruta, encoding="utf-8") as archivo:
# - Captura FileNotFoundError con try/except.
