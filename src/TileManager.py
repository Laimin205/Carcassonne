"""
TileManager.py

Модуль управления тайлами в игре

Содержит класс TileManager, который отвечает за:
    создание, хранение и управление тайлами
    обработку пользовательского ввода
    проверку правил размещения
"""
import json
import pygame as pg
from random import shuffle

from src.Graphics import Graphics
from src.Tile import Tile
from settings import TILES_PATH, TILES_NUMBER
from src.GameObjectManager import GameObjectManager


class TileManager:
    """
    Менеджер тайлов, отвечающий за игровую механику размещения тайлов

    Attributes:
        _tiles_image (pg.Surface): спрайт-лист всех тайлов
        _tiles (list[Tile]): список всех тайлов в игре, а также "игровой мешок"
        _idx (int): индекс текущего активного тайла в мешке
        _prev_mouse_pos (tuple[int, int]): позиция мыши при нажатии
        _grid (dict[tuple[int, int], Tile]): размещённые тайлы на поле
    """
    def __init__(self) -> None:
        """
        Инициализирует менеджер тайлов

        Загружает спрайт-лист, подготавливает структуры хранения и создает начальный набор тайлов
        """
        self._tiles_image: pg.Surface = pg.image.load(TILES_PATH)
        self._tiles: list[Tile] = []
        self._idx: int = 0
        self._prev_mouse_pos: tuple[int, int] = (0, 0)
        self._grid: dict[tuple[int, int], Tile] = {}

        self.create_tiles()

    def create_tiles(self) -> None:
        """
        Создаёт все тайлы из файла tile_data.json, и перемешивает их для игры
        Размещает начальный тайл
        """
        with open('tile_data.json', 'r', encoding='utf-8') as f:
            tiles_data = json.load(f)

        for data in tiles_data:
            for _ in range(data["count"]):
                self._tiles.append(Tile(data, self._tiles_image))

        shuffle(self._tiles)
        initial_one = Tile({'asset_x': 3, 'asset_y': 2,
                            'sides': ['city', 'road', 'field', 'road'],
                            'roads': [[5, 11]],
                            'cities': [[2]],
                            'fields': [[4, 12], [6, 7, 9, 10]],
                            'borders_cities': [[2], []]},
                           self._tiles_image)
        self.save_tile(initial_one, (0, 0))
        self._tiles.insert(0, initial_one)

    def save_tile(self, tile: Tile, pos: tuple[int, int]) -> None:
        """
        Сохраняет тайл на игровом поле

        Устанавливает позицию тайла, создаёт связанные игровые объекты
        и добавляет тайл в сетку

        Args:
            tile (Tile): размещаемый тайл
            pos (tuple[int, int]): координаты клетки в сетке
        """
        tile.pos = pos
        GameObjectManager.create_objects_from_tile(tile)
        self._grid[pos] = tile
        self._idx += 1

    def draw(self, window: Graphics) -> None:
        """
        Отрисовывает все тайлы на экране

        Args:
            window (Graphics): объект окна (интерфейс, предоставляющий глобальные данные)
        """
        for tile in self._tiles:
            tile.draw(window)

    def draw_current_tile(self, window: Graphics) -> None:
        """
        Отрисовывает текущий активный тайл в левом верхнем углу экрана и число оставшихся тайлов

        Args:
            window (Graphics): объект окна (интерфейс, предоставляющий глобальные данные)
        """
        if self._idx == TILES_NUMBER:
            return
        screen = window.get_screen()
        pg.draw.rect(screen, (255, 0, 0), (0, 0, 140, 140))
        self._tiles[self._idx].draw_pos(window, 5, 5, 0.5)

        pg.draw.rect(screen, (255, 0, 0), (0, 140, 50, 40))
        myfont = pg.font.Font(None, 40)
        text = myfont.render(str(TILES_NUMBER - self._idx), True, (255, 255, 122))
        screen.blit(text, (10, 145))

    def handle_event(self, event: pg.event.Event, window: Graphics) -> None:
        """
        Обрабатывает события мыши

        Поддерживает:
        - лкм: выбор и размещение тайла
        - лкм: поворот тайла

        Args:
            event (pg.event): событие
            window (Graphics): объект окна (интерфейс, предоставляющий глобальные данные)
        """
        if self._idx == TILES_NUMBER:
            return

        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                self._prev_mouse_pos = event.pos
            elif event.button == 3:
                self._tiles[self._idx].rotate()
        elif event.type == pg.MOUSEBUTTONUP:
            if event.button == 1 and self._prev_mouse_pos == event.pos:
                grid_pos = window.get_grid_pos(event.pos)
                if self.is_placeable_here(self._tiles[self._idx], grid_pos):
                    self.save_tile(self._tiles[self._idx], grid_pos)

    def is_placeable_here(self, cur_tile: Tile, grid_pos: tuple[int, int]) -> bool:
        """
        Проверяет возможность размещения тайла в указанной позиции

        Условия:
        - клетка не занята
        - хотя бы одна соседняя клетка существует
        - стороны тайлов совпадают по правилам

        Args:
            cur_tile (Tile): текущий тайл
            grid_pos (tuple[int, int]): координаты на сетке

        Returns:
            bool: True, если тайл можно разместить
        """
        x, y = grid_pos
        if grid_pos in self._grid:
            return False

        count = 0
        if (x - 1, y) in self._grid:
            count += 1
            if cur_tile.left != self._grid[(x - 1, y)].right:
                return False

        if (x + 1, y) in self._grid:
            count += 1
            if cur_tile.right != self._grid[(x + 1, y)].left:
                return False

        if (x, y - 1) in self._grid:
            count += 1
            if cur_tile.up != self._grid[(x, y - 1)].down:
                return False

        if (x, y + 1) in self._grid:
            count += 1
            if cur_tile.down != self._grid[(x, y + 1)].up:
                return False

        return count != 0