"""
Tile.py

Модуль для работы с тайлами игрового поля

Содержит класс Tile, который отвечает за:
    извлечение изображения тайла из спрайт-листа
    хранение состояния тайла (позиция, поворот, стороны, статус)
    отображение тайла на экране по заданным параметрам
    управление положением и поворотом тайла
    предоставление информации о сторонах тайла
"""
import pygame as pg

from settings import TILE_SIZE
from src.Graphics import Graphics

class Tile:
    """
    Класс, представляющий тайл игрового поля

    Attributes:
        _x_pos (int): координата по Ox в сетке
        _y_pos (int): координата по Oy в сетке
        _rotation (int): угол поворота по часовой стрелке (в градусах)
        _sides (list[str]): типы сторон в порядке [верх, право, низ, лево]
        _status (str): текущее состояние тайла
            - "bag": тайл находится в мешке
            - "hold": тайл примеряется на поле - TODO
            - "placed": тайл размещен на поле
    """
    def __init__(self, data: dict, tiles_image: pg.Surface,
                 x_pos: int = 0, y_pos: int = 0) -> None:
        """
        Инициализирует новый тайл

        Args:
            data (dict): словарь с данными из tile_data.json, содержащий:
                - asset_x (int): позиция тайла по Ox в спрайт-листе
                - asset_y (int): позиция тайла по Oy в спрайт-листе
                - sides (list[str]): типы сторон тайла
            tiles_image (pg.Surface): изображение со всеми тайлами
            x_pos (int): координаты тайла в сетке по Ox
            y_pos (int): координаты тайла в сетке по Oy
        """
        self._sprite: pg.Surface = tiles_image.subsurface(
            (TILE_SIZE * data["asset_x"], TILE_SIZE * data["asset_y"],
             TILE_SIZE, TILE_SIZE)).copy()
        self._x_pos: int = x_pos
        self._y_pos: int = y_pos
        self._rotation: int = 0
        self._sides: list[str] = list(data["sides"])
        self._roads: list[list[int]] = list(data["roads"])
        self._cities: list[list[int]] = list(data["cities"])
        self._bonus: int = data["bonus"] if "bonus" in data else 0
        self._monastery: bool = "monastery" in data
        self._status: str = "bag" # "bag", "hold", "placed"

    def draw(self, window: Graphics) -> None:
        """
        Отрисовывает тайл в окне на основе текущего состояния

        Args:
            window (Graphics): класс окна, предоставляющий необходимые для отображения данные (экран, масштаб, смещение)
        """
        if self._status == "bag":
            return

        screen, scale, x, y = window.get_for_draw()
        scaled_size = int(TILE_SIZE * scale)
        scaled_sprite = pg.transform.rotozoom(self._sprite, self._rotation,
                                              scale)
        screen.blit(scaled_sprite, (self._x_pos * scaled_size + x,
                                    self._y_pos * scaled_size + y))

    def draw_pos(self, window: Graphics, x: int = 0, y: int = 0,
                 scale: float = 1) -> None:
        """
        Отображает тайл в окне по заданным координатам и масштабу

        Args:
            window (Graphics): объект окна (интерфейс, предоставляющий глобальные данные)
            x (int): координата левого верхнего угла тайла по Ox в окне
            y (int): координата левого верхнего угла тайла по Oy в окне
            scale (float): масштаб
        """
        screen = window.get_screen()
        scaled_sprite = pg.transform.rotozoom(self._sprite, self._rotation,
                                              scale)
        screen.blit(scaled_sprite, (x, y))

    @property
    def pos(self) -> tuple[int, int]:
        """
        Текущая позиция объекта на игровом поле

        Returns:
            tuple[int, int]: координаты
        """
        return self._x_pos, self._y_pos

    @pos.setter
    def pos(self, new_pos: tuple[int, int]) -> None:
        """
        Устанавливает позицию тайла в игровой сетке и переводит его в состояние "placed"

        Args:
            pos (tuple[int, int]): координаты клетки в игровой сетке
        """
        x, y = new_pos
        self._x_pos = x
        self._y_pos = y
        self._status = "placed"

    def rotate(self) -> None:
        """
        Поворачивает тайл на 90 градусов по часовой стрелке и обновляет порядок сторон тайла
        """
        self._rotation = (self._rotation + 270) % 360
        self._sides = self._sides[-1:] + self._sides[:-1]

    @property
    def up(self) -> str:
        """
        Возвращает тип верхней стороны тайла

        Returns:
            str: тип верхней стороны тайла
        """
        return self._sides[0]

    @property
    def right(self) -> str:
        """
        Возвращает тип правой стороны тайла

        Returns:
            str: тип правой стороны тайла
        """
        return self._sides[1]

    @property
    def down(self) -> str:
        """
        Возвращает тип нижней стороны тайла

        Returns:
            str: тип нижней стороны тайла
        """
        return self._sides[2]

    @property
    def left(self) -> str:
        """
        Возвращает тип левой стороны тайла

        Returns:
            str: тип левой стороны тайла
        """
        return self._sides[3]

    def get_roads(self) -> list[list[int]]:
        """
        Возвращает список дорог тайла с учётом текущего поворота

        Returns:
            list[list[int]]: список соединений дорог
        """
        delta = (self._rotation // 90) * 3
        self._roads = [[(i - delta + 12) % 12 for i in obj] for obj in self._roads]
        return self._roads

    def get_cities(self) -> list[list[int]]:
        """
        Возвращает список городов тайла с учётом текущего поворота

        Returns:
            list[list[int]]: список соединений городов
        """
        delta = (self._rotation // 90) * 3
        self._cities = [[(i - delta + 12) % 12 for i in obj] for obj in self._cities]
        return self._cities

    def is_monastery(self) -> bool:
        """
        Проверяет, содержит ли тайл монастырь

        Returns:
            bool: True, если тайл является монастырём
        """
        return self._monastery

    @property
    def bonus(self):
        """
        Дополнительные баллы, если есть)

        Returns:
            int: значение бонуса или 0
        """
        return self._bonus
