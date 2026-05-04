"""
Хранит список всех сущностей

Объединяет их, отслеживает завершение, завершает, подсчитывает баллы

Выставление мипла?
"""

from src.Road import Road
from pprint import pprint

class GameObjectManager:
    objects_list = []
    objects_grid = {}
    cnt = 0
    to_be_updated = []

    @classmethod
    def create_objects_from_tile(cls, tile):
        cls.create_roads(tile)
        cls.create_cities(tile)
        cls.create_monasteries(tile)

    @classmethod
    def create_roads(cls, tile):
        x, y = tile.get_pos()
        for connections in tile.get_roads():
            cls.to_be_updated.append(Road(cls.cnt, x, y, connections))
            cls.cnt += 1
        cls.objects_list += cls.to_be_updated

    @classmethod
    def create_cities(cls, tile): ...

    @classmethod
    def create_monasteries(cls, tile): ...

    @classmethod
    def bind_new_objects(cls):
        for obj in cls.to_be_updated:
            pos = obj.get_pos()

            for adjacent_pos in obj.get_connections():

                if adjacent_pos not in cls.objects_grid:
                    continue

                for adjacent_obj in cls.objects_grid[adjacent_pos]:
                    if pos in adjacent_obj.get_connections():
                        obj.connect_object(adjacent_obj)
                        adjacent_obj.connect_object(obj)

            if pos not in cls.objects_grid:
                cls.objects_grid[pos] = []
            cls.objects_grid[pos].append(obj)

        cls.spread_owning()
        cls.to_be_updated = []

        if cls.cnt >= 5:
            pprint(cls.objects_grid)
            pprint(cls.objects_list)

    @classmethod
    def spread_owning(cls):
        for obj in cls.to_be_updated:
            ...