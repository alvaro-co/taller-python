"""Nivel 0 — FizzBuzz.

Enunciado
---------
Devuelve una lista de strings con los números del 1 al ``n``, ambos incluidos.
Sustituye cada número según estas reglas:

- Múltiplo de 3 → ``"Fizz"``
- Múltiplo de 5 → ``"Buzz"``
- Múltiplo de 3 y de 5 → ``"FizzBuzz"``
- Cualquier otro número → el número convertido a string

Ejemplos
--------
>>> fizzbuzz(5)
['1', '2', 'Fizz', '4', 'Buzz']

>>> fizzbuzz(15)[-1]
'FizzBuzz'
"""


def fizzbuzz(n: int) -> list[str]:
    """Devuelve la secuencia de FizzBuzz desde 1 hasta ``n`` (incluido)."""
    raise NotImplementedError("¡Tu código va aquí!")


if __name__ == "__main__":
    resultado = fizzbuzz(15)
    print("FizzBuzz del 1 al 15:")
    print("\n".join(resultado))


# -----------------------------------------------------------------------------
# Pistas
# -----------------------------------------------------------------------------
# - range(1, n + 1) genera los números del 1 al n.
# - El operador % permite comprobar si un número es múltiplo de otro.
# - Puedes usar un bucle for o una list comprehension.
