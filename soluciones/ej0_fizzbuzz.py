"""Nivel 0 — FizzBuzz (solución).

Devuelve una lista de strings del 1 al ``n``, sustituyendo los múltiplos de 3,
de 5 y de ambos por ``"Fizz"``, ``"Buzz"`` y ``"FizzBuzz"`` respectivamente.
"""


def fizzbuzz(n: int) -> list[str]:
    """Devuelve la secuencia de FizzBuzz desde 1 hasta ``n`` (incluido)."""
    return [
        "FizzBuzz"
        if numero % 15 == 0
        else "Fizz"
        if numero % 3 == 0
        else "Buzz"
        if numero % 5 == 0
        else str(numero)
        for numero in range(1, n + 1)
    ]


if __name__ == "__main__":
    resultado = fizzbuzz(15)
    print("FizzBuzz del 1 al 15:")
    print("\n".join(resultado))
