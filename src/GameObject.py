"""
GameObject.py

Базовый класс для игровых объектов (дороги, города, монастыри, поля)

Определяет общую структуру и поведение:
    хранение позиции и идентификаторов
    связи с соседними объектами
    объединение в группы
    отслеживание состояния объекта
"""

from typing import Self

class GameObject:
    """
    Базовый класс игрового объекта

    Представляет часть структуры, которая может соединяться с другими объектами

    Attributes:
        _id (int): идентификатор объекта
        _group_id (int): идентификатор группы
        _x_pos (int): координата по Ox в сетке
        _y_pos (int): координата по Oy в сетке
        _connect_to_grid (list[(int, int)]): список клеток сетки с объектами-соседями
        _bind_to_object (list[GameObject]): список объектов-соседей
        _status (str): текущий статус объекта
            - placed - размещен, не завершен
            - fully-connected - соединен со всеми ожидаемыми соседями
            - finished - с соседями образуют завершенную игровую структуру
    """

    def __init__(self, obj_id: int, x_pos: int, y_pos: int,
                 connects_to: list[int]) -> None:
        """
        Инициализирует игровой объект

        Создаёт объект с заданной позицией и формирует список соединений с соседними клетками

        Args:
            obj_id (int): уникальный идентификатор объекта
            x_pos (int): координата по X в игровой сетке
            y_pos (int): координата по Y в игровой сетке
            connects_to (list[int]): список направлений соединений
        """

        self._id: int = obj_id
        self._group_id: int = obj_id
        self._x_pos: int = x_pos
        self._y_pos: int = y_pos
        self._connect_to_grid: list[tuple[int, int]] = []
        self._bind_to_object: list[GameObject] = []
        self._status: str = "placed" # placed -> fully-connected -> finished
        self._point_coef = 0

        self.create_from_list(connects_to)

    def create_from_list(self, connects_to: list[int]) -> None:
        """
        Формирует список соединений с соседними клетками

        На основе списка сторон создаёт координаты соседних позиций

        Args:
            connects_to (list[int]): список направлений соединений
        """
        for side in connects_to:
            if side == 2:
                self._connect_to_grid.append((self._x_pos, self._y_pos - 1))
            elif side == 5:
                self._connect_to_grid.append((self._x_pos + 1, self._y_pos))
            elif side == 8:
                self._connect_to_grid.append((self._x_pos, self._y_pos + 1))
            elif side == 11:
                self._connect_to_grid.append((self._x_pos - 1, self._y_pos))

    def __repr__(self) -> str:
        temp = self.get_adjacent_id()
        return f"id: {self._id}, status: {self._status}, group: {self._group_id}, pos: ({self._x_pos}, {self._y_pos}), connects_to: {self._connect_to_grid}, binds with: {temp}"

    @property
    def pos(self) -> tuple[int, int]:
        return self._x_pos, self._y_pos

    @pos.setter
    def pos(self, new_pos: tuple[int, int]) -> None:
        x, y = new_pos
        self._x_pos = x
        self._y_pos = y

    @property
    def id(self) -> int:
        return self._id

    @property
    def group_id(self) -> int:
        return self._group_id

    @group_id.setter
    def group_id(self, new_group_id: int) -> None:
        self._group_id = new_group_id

    def get_grid_connection(self) -> list[tuple[int, int]]:
        """
        Возвращает список координат, с которыми связан объект

        Returns:
            list[tuple[int, int]]: список соседних позиций
        """
        return self._connect_to_grid

    def get_obj_binding(self) -> list[Self]:
        """
        Возвращает список связанных игровых объектов

        Returns:
            list[GameObject]: связанные объекты
        """
        return self._bind_to_object

    def get_adjacent_groups(self) -> list[int]:
        """
        Возвращает идентификаторы групп соседних объектов

        Returns:
            list[int]: список group_id
        """
        temp = []
        for obj in self._bind_to_object:
            temp.append(obj.group_id)
        return temp

    def get_adjacent_id(self) -> list[int]:
        """
        Возвращает идентификаторы соседних объектов

        Returns:
            list[int]: список id
        """
        temp = []
        for obj in self._bind_to_object:
            temp.append(obj.id)
        return temp

    def bind_object(self, other: Self) -> None:
        """
        Связывает текущий объект с другим

        Args:
            other (GameObject): объект для связи
        """
        self._bind_to_object.append(other)

    @property
    def status(self) -> str:
        """
        Текущий статус объекта
            placed - размещен, не завершен
            fully-connected - соединен со всеми ожидаемыми соседями
            finished - с соседями образуют завершенную игровую структуру

        Автоматически обновляет статус до fully-connected, если все соединения реализованы

        Returns:
            str: статус объекта
        """
        if self._status != "placed":
            return self._status

        if len(self._bind_to_object) == len(self._connect_to_grid):
            self._status = "fully-connected"
        return self._status

    @status.setter
    def status(self, new_status: str) -> None:
        self._status = new_status

    @property
    def type(self) -> str:
        """
        Тип игрового поля

        Returns:
            str: название типа в верхнем регистре
        """
        return self.__class__.__name__.upper()

    @property
    def bonus(self):
        return 0

    def count_points(self, pos_list: list[tuple[int, int]], bonus_list: list[int]) -> int:
        """
        Базовый подсчёт очков объекта

        Args:
            pos_list (list[tuple[int, int]]): позиции всех сегментов объекта
            bonus_list (list[int]): допбаллы всех сегментов

        Returns:
            int: итоговые очки
        """
        return self._point_coef * (len(set(pos_list)) + sum(bonus_list))