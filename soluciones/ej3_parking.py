"""Nivel 3 — Parking, clases y métodos especiales (solución)."""


class ParkingSystem:
    """Gestiona las plazas libres de un parking por tamaño de coche."""

    def __init__(self, big: int, medium: int, small: int) -> None:
        """Crea el parking con la cantidad inicial de plazas de cada tipo."""
        self.plazas_libres: dict[int, int] = {1: big, 2: medium, 3: small}

    def add_car(self, car_type: int) -> bool:
        """Intenta aparcar un coche del tipo indicado.

        Devuelve ``True`` si había una plaza libre de ese tipo y la ocupa.
        Devuelve ``False`` si no quedan plazas o si el tipo no existe.
        """
        if car_type not in self.plazas_libres or self.plazas_libres[car_type] <= 0:
            return False
        self.plazas_libres[car_type] -= 1
        return True

    def __str__(self) -> str:
        """Devuelve un resumen legible de las plazas libres."""
        return (
            "Plazas libres -> "
            f"Grandes: {self.plazas_libres[1]}, "
            f"Medianas: {self.plazas_libres[2]}, "
            f"Pequeñas: {self.plazas_libres[3]}"
        )

    def __len__(self) -> int:
        """Devuelve el número total de plazas libres."""
        return sum(self.plazas_libres.values())


if __name__ == "__main__":
    parking = ParkingSystem(big=1, medium=1, small=1)
    for tipo in (1, 1, 2, 3, 4):
        print(f"add_car({tipo}) -> {parking.add_car(tipo)}")
    print(parking)
    print(f"Plazas libres en total: {len(parking)}")
