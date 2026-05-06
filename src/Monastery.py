"""
Monastery.py

Модуль, содержащий класс монастыря
"""
from src.GameObject import GameObject

class Monastery(GameObject):
    """
    Класс монастыря

    Представляет одиночный объект, завершение которого определяется наличием соседних тайлов
    """
    def __init__(self, obj_id: int, x_pos: int, y_pos: int,
                 connects_to: list[int]) -> None:
        super().__init__(obj_id, x_pos, y_pos, connects_to)
        self._point_coef = 9

    def __repr__(self) -> str:
        return "Monastery~ " + super().__repr__()

    def count_points(self, pos_list: list[tuple[int, int]], bonus_list: list[int]) -> int:
        return 9