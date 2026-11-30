"""Tests del ejercicio 0: FizzBuzz."""

from ejercicios.ej0_fizzbuzz import fizzbuzz


def test_fizzbuzz_del_1_al_15_sigue_todas_las_reglas() -> None:
    esperado = [
        "1",
        "2",
        "Fizz",
        "4",
        "Buzz",
        "Fizz",
        "7",
        "8",
        "Fizz",
        "Buzz",
        "11",
        "Fizz",
        "13",
        "14",
        "FizzBuzz",
    ]
    assert fizzbuzz(15) == esperado


def test_fizzbuzz_devuelve_strings() -> None:
    assert all(isinstance(valor, str) for valor in fizzbuzz(5))


def test_fizzbuzz_con_n_cero_devuelve_lista_vacia() -> None:
    assert fizzbuzz(0) == []
