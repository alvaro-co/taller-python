"""Nivel 1 — Palíndromos y lectura de ficheros (solución)."""

from pathlib import Path

RUTA_FRASES = Path(__file__).resolve().parent.parent / "inputs" / "frases.txt"


def es_palindromo(texto: str) -> bool:
    """Indica si ``texto`` es un palíndromo.

    Solo se consideran caracteres alfanuméricos y no se distingue entre
    mayúsculas y minúsculas. Un texto vacío (o sin caracteres alfanuméricos)
    se considera palíndromo.
    """
    caracteres = [caracter.lower() for caracter in texto if caracter.isalnum()]
    return caracteres == caracteres[::-1]


def contar_palindromos_archivo(ruta: str) -> int:
    """Cuenta las líneas palíndromas de un archivo de texto.

    Ignora las líneas vacías o formadas solo por espacios. Si el archivo no
    existe, devuelve 0.
    """
    contador = 0
    try:
        with open(ruta, encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea and es_palindromo(linea):
                    contador += 1
    except FileNotFoundError:
        return 0
    return contador


if __name__ == "__main__":
    frase = "Anita lava la tina"
    print(f"¿'{frase}' es un palíndromo? {es_palindromo(frase)}")
    print(
        "Palíndromos encontrados en "
        f"{RUTA_FRASES.name}: {contar_palindromos_archivo(str(RUTA_FRASES))}"
    )
