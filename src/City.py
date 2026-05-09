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
        """
        Инициализирует сегмент города

        Args:
            obj_id (int): идентификатор
            x_pos (int): координата X
            y_pos (int): координата Y
            connects_to (list[int]): списой идентификаторов объектов-соседей
            bonus (int): наличие щита
        """
        super().__init__(obj_id, x_pos, y_pos, connects_to)
        self._bonus = bonus
        self._point_coef = 2

    def __repr__(self) -> str:
        return "CITY~ " + super().__repr__()

    @property
    def bonus(self):
        """
        Дополнительный балл

        Returns:
            int: допбалл за наличие щита
        """
        return self._bonus

    def count_points(self, pos_list: list[tuple[int, int]], bonus_list: list[int]) -> int:
        """
        Подсчёт очков завершенного города

        Args:
            pos_list (list[tuple[int, int]]): позиции сегментов города
            bonus_list (list[int]): допбаллы сегментов

        Returns:
            int: итоговые очки
        """
        print(f"tiles positions in group: {pos_list}, \nbonuses of objects in group: {bonus_list}")
        return super().count_points(pos_list, bonus_list)