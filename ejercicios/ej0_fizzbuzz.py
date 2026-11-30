"""Nivel 0 — FizzBuzz.

Enunciado
---------
Dado un número entero n, devuelve un arreglo de cadenas de texto answer (indexado desde 1) donde:

    answer[i] == "FizzBuzz" si i es divisible por 3 y por 5.

    answer[i] == "Fizz" si i es divisible por 3.

    answer[i] == "Buzz" si i es divisible por 5.

    answer[i] == i (como una cadena de texto) si ninguna de las condiciones anteriores se cumple.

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
