"""Tests del ejercicio 1: palíndromos y lectura de archivos."""

from pathlib import Path

import pytest

from ejercicios.ej1_palindromos import (
    contar_palindromos_archivo,
    es_palindromo,
)

RUTA_FRASES = Path(__file__).resolve().parents[1] / "inputs" / "frases.txt"


@pytest.mark.parametrize(
    "texto",
    [
        "",
        "   ",
        "A",
        "Anita lava la tina",
        "A man, a plan, a canal: Panama",
        "Was it a car or a cat I saw?",
        "12321",
    ],
)
def test_reconoce_palindromos(texto: str) -> None:
    assert es_palindromo(texto) is True


@pytest.mark.parametrize(
    "texto",
    [
        "Hola, mundo",
        "Python",
        "12345",
        "La programación no es magia",
    ],
)
def test_rechaza_textos_que_no_son_palindromos(texto: str) -> None:
    assert es_palindromo(texto) is False


def test_contar_palindromos_ignora_lineas_vacias_y_no_palindromas(
    tmp_path: Path,
) -> None:
    archivo = tmp_path / "frases.txt"
    archivo.write_text(
        "Anita lava la tina\n"
        "\n"
        "   \n"
        "Hola, mundo\n"
        "A man, a plan, a canal: Panama\n",
        encoding="utf-8",
    )

    assert contar_palindromos_archivo(str(archivo)) == 2


def test_contar_palindromos_devuelve_cero_si_el_archivo_no_existe(
    tmp_path: Path,
) -> None:
    ruta_inexistente = tmp_path / "no_existe.txt"

    assert contar_palindromos_archivo(str(ruta_inexistente)) == 0


def test_contar_palindromos_en_el_archivo_del_taller() -> None:
    assert contar_palindromos_archivo(str(RUTA_FRASES)) == 8
