"""Nivel 3 — Parking, clases y métodos especiales.

Vas a modelar un parking con plazas de tres tamaños:

- Tipo ``1``: plaza grande.
- Tipo ``2``: plaza mediana.
- Tipo ``3``: plaza pequeña.

La clase tiene dos métodos: 
- __init__(self, big, medium, small), inicializa el objeto ParkingSystem.
- add_car(self, car_type), toma un valor car_type entre 1, 2 y 3 y si quedan
  espacios del tipo de coche devuelve true y elimina ese espacio, si no quedan
  espacios devuelve false. 
  
Ejemplo
-------
>>> parking = ParkingSystem(big=1, medium=1, small=1)
>>> parking.add_car(1)
True
>>> parking.add_car(1)
False
>>> str(parking)
'Plazas libres -> Grandes: 0, Medianas: 1, Pequeñas: 1'
>>> len(parking)
2
"""


class ParkingSystem:
    """Gestiona las plazas libres de un parking por tamaño de coche."""

    def __init__(self, big: int, medium: int, small: int) -> None:
        """Crea el parking con la cantidad inicial de plazas de cada tipo."""
        raise NotImplementedError("¡Tu código va aquí!")

    def add_car(self, car_type: int) -> bool:
        """Intenta aparcar un coche del tipo indicado.

        Devuelve ``True`` si había una plaza libre de ese tipo y la ocupa.
        Devuelve ``False`` si no quedan plazas o si el tipo no existe.
        """
        raise NotImplementedError("¡Tu código va aquí!")

    def __str__(self) -> str:
        """Devuelve un resumen legible de las plazas libres.

        El formato debe ser exactamente:
        ``"Plazas libres -> Grandes: X, Medianas: Y, Pequeñas: Z"``.
        """
        raise NotImplementedError("¡Tu código va aquí!")

    def __len__(self) -> int:
        """Devuelve el número total de plazas libres."""
        raise NotImplementedError("¡Tu código va aquí!")


if __name__ == "__main__":
    parking = ParkingSystem(big=1, medium=1, small=1)
    for tipo in (1, 1, 2, 3, 4):
        print(f"add_car({tipo}) -> {parking.add_car(tipo)}")
    print(parking)
    print(f"Plazas libres en total: {len(parking)}")


# -----------------------------------------------------------------------------
# Pistas
# -----------------------------------------------------------------------------
# - Guarda las plazas en un diccionario {1: big, 2: medium, 3: small}.
# - __init__ se ejecuta al crear el objeto.
# - __str__ define el texto que devuelve str(objeto).
# - __len__ define el número que devuelve len(objeto).
# - sum(self.plazas.values()) suma todas las plazas libres.
