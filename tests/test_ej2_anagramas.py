"""Tests del ejercicio 2: agrupación de anagramas y lectura de palabras."""

from pathlib import Path

from ejercicios.ej2_anagramas import agrupar_anagramas, leer_palabras

RUTA_PALABRAS = Path(__file__).resolve().parents[1] / "inputs" / "palabras.txt"


def normalizar(grupos: list[list[str]]) -> list[list[str]]:
    """Prepara los grupos para compararlos sin depender del orden."""
    return sorted(
        sorted(palabra.lower() for palabra in grupo)
        for grupo in grupos
    )


def test_agrupa_anagramas_sin_depender_del_orden() -> None:
    palabras = ["eat", "tea", "tan", "ate", "nat", "bat"]

    resultado = agrupar_anagramas(palabras)
    esperado = [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

    assert normalizar(resultado) == normalizar(esperado)


def test_agrupa_anagramas_ignorando_mayusculas() -> None:
    palabras = ["Amor", "ROMA", "Ramo", "mora"]

    resultado = agrupar_anagramas(palabras)

    assert len(resultado) == 1
    assert sorted(resultado[0]) == sorted(palabras)


def test_agrupar_una_lista_vacia_devuelve_lista_vacia() -> None:
    assert agrupar_anagramas([]) == []


def test_leer_palabras_limpia_espacios_e_ignora_lineas_vacias(
    tmp_path: Path,
) -> None:
    archivo = tmp_path / "palabras.txt"
    archivo.write_text("  eat  \n\ntea\n   \nate\n", encoding="utf-8")

    assert leer_palabras(str(archivo)) == ["eat", "tea", "ate"]


def test_el_archivo_del_taller_tiene_treinta_palabras() -> None:
    assert len(leer_palabras(str(RUTA_PALABRAS))) == 30
