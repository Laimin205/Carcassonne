"""
Road.py

Модуль, содержащий класс дороги
"""
from src.GameObject import GameObject

class Road(GameObject):
    """
    Класс дороги

    Представляет сегмент дороги, который может соединяться с другими дорогами на соседних тайлах
    """
    def __init__(self, obj_id: int, x_pos: int, y_pos: int,
                 connects_to: list[int]) -> None:
        """
        Инициализация дороги

        Args:
            obj_id (int): идентификатор
            x_pos (int): координата X
            y_pos (int): координата Y
            connects_to (list[int]): списой идентификаторов объектов-соседей
        """
        super().__init__(obj_id, x_pos, y_pos, connects_to)
        self._point_coef = 1

    def __repr__(self) -> str:
        return "ROAD~ " + super().__repr__()