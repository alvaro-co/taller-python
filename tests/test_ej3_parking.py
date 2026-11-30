"""Tests del ejercicio 3: ParkingSystem y métodos especiales."""

from ejercicios.ej3_parking import ParkingSystem


def test_crea_el_parking_con_las_plazas_iniciales() -> None:
    parking = ParkingSystem(big=2, medium=3, small=4)

    assert len(parking) == 9
    assert (
        str(parking)
        == "Plazas libres -> Grandes: 2, Medianas: 3, Pequeñas: 4"
    )


def test_add_car_ocupa_plazas_y_actualiza_el_estado() -> None:
    parking = ParkingSystem(big=1, medium=1, small=1)

    assert parking.add_car(1) is True
    assert parking.add_car(1) is False
    assert parking.add_car(2) is True
    assert parking.add_car(3) is True

    assert len(parking) == 0
    assert (
        str(parking)
        == "Plazas libres -> Grandes: 0, Medianas: 0, Pequeñas: 0"
    )


def test_add_car_rechaza_tipos_que_no_existen() -> None:
    parking = ParkingSystem(big=1, medium=0, small=0)

    assert parking.add_car(0) is False
    assert parking.add_car(4) is False
    assert len(parking) == 1


def test_add_car_no_reutiliza_plazas_de_otro_tamano() -> None:
    parking = ParkingSystem(big=0, medium=1, small=2)

    assert parking.add_car(3) is True
    assert parking.add_car(3) is True
    assert parking.add_car(3) is False
    assert parking.add_car(1) is False
    assert len(parking) == 1
