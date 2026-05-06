"""
City.py

Модуль, содержащий класс города
"""
from src.GameObject import GameObject

class City(GameObject):
    """
    Класс города

    Представляет часть города, объединяемую с другими сегментами в единую структуру
    """
    def __init__(self, obj_id: int, x_pos: int, y_pos: int,
                 connects_to: list[int], bonus) -> None:
        super().__init__(obj_id, x_pos, y_pos, connects_to)
        self._bonus = bonus
        self._point_coef = 2

    def __repr__(self) -> str:
        return "CITY~ " + super().__repr__()

    @property
    def bonus(self):
        return self._bonus

    def count_points(self, pos_list: list[tuple[int, int]], bonus_list: list[int]) -> int:
        print(f"tiles positions in group: {pos_list}, \nbonuses of objects in group: {bonus_list}")
        return super().count_points(pos_list, bonus_list)