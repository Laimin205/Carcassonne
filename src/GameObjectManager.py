"""
Хранит список всех сущностей

Объединяет их, отслеживает завершение, завершает, подсчитывает баллы

Выставление мипла?
"""

from src.Road import Road
from src.City import City
from src.Monastery import Monastery

class GameObjectManager:
    objects_list = []
    objects_grid = {}
    cnt = 0
    to_be_updated = []
    monasteries = set()

    @classmethod
    def create_objects_from_tile(cls, tile):
        cls.create_roads(tile)
        cls.create_cities(tile)
        cls.create_monasteries(tile)
        cls.objects_list += cls.to_be_updated

        cls.bind_new_objects()

    @classmethod
    def create_roads(cls, tile):
        x, y = tile.get_pos()
        for connections in tile.get_roads():
            cls.to_be_updated.append(Road(cls.cnt, x, y, connections))
            cls.cnt += 1

    @classmethod
    def create_cities(cls, tile):
        x, y = tile.get_pos()
        for connections in tile.get_cities():
            cls.to_be_updated.append(City(cls.cnt, x, y, connections))
            cls.cnt += 1

    @classmethod
    def create_monasteries(cls, tile):
        x, y = tile.get_pos()
        if tile.is_monastery():
            cls.to_be_updated.append(Monastery(cls.cnt, x, y, []))
            cls.cnt += 1

    @classmethod
    def bind_new_objects(cls):
        for obj in cls.to_be_updated:
            pos = obj.get_pos()

            for adjacent_pos in obj.get_grid_connection():

                if adjacent_pos not in cls.objects_grid:
                    continue

                for adjacent_obj in cls.objects_grid[adjacent_pos]:
                    if pos in adjacent_obj.get_grid_connection():
                        obj.bind_object(adjacent_obj)
                        adjacent_obj.bind_object(obj)

            if pos not in cls.objects_grid:
                cls.objects_grid[pos] = []
            cls.objects_grid[pos].append(obj)

            cls.spread_group(obj)

    @classmethod
    def spread_group(cls, obj):
        adj_groups = set(obj.get_adjacent_groups())
        if len(adj_groups) == 0:
            return

        new_group_id = min(adj_groups)

        if len(adj_groups) == 1 or new_group_id == obj.get_group_id():
            obj.set_group_id(new_group_id)
            return
        obj.set_group_id(new_group_id)

        for obj in obj.get_obj_binding():
            cls.spread_group(obj)

    @classmethod
    def check_finished(cls):
        for obj in cls.to_be_updated:
            if obj.get_type() == "MONASTERY":
                print(f"-------- placed {obj.get_type()}-obj №{obj.get_group_id()}")
                cls.monasteries.add(obj)
                continue

            used = {}
            cls.update_status_via_dfs(obj, used)

            print(f"---- placed {obj.get_type()}-obj in group №{obj.get_group_id()} : {used}")
            if len(set(used.values())) == 1 and list(used.values())[0] == "fully-connected":
                cls.set_finished_via_dfs(obj, set())
                print(f"---------- finished {obj.get_type()}-group №{obj.get_group_id()} : {list(used.keys())}")

        cls.check_monasteries()

        if len(cls.to_be_updated) > 0:
            print()
        cls.to_be_updated = []

    @classmethod
    def check_monasteries(cls):
        finished_ones = set()
        for obj in cls.monasteries:
            if cls.is_monastery_finished(obj):
                finished_ones.add(obj)

        for obj in finished_ones:
            print(f"---------- finished {obj.get_type()}-obj №{obj.get_group_id()}")

        cls.monasteries -= finished_ones

    @classmethod
    def update_status_via_dfs(cls, obj, used):
        if obj.get_id() in used:
            return

        used[obj.get_id()] = obj.get_status()

        for adjacent_obj in obj.get_obj_binding():
            cls.update_status_via_dfs(adjacent_obj, used)


    @classmethod
    def set_finished_via_dfs(cls, obj, used):
        if obj.get_id() in used:
            return

        used.add(obj.get_id())
        obj.set_status("finished")

        for adjacent_obj in obj.get_obj_binding():
            cls.set_finished_via_dfs(adjacent_obj, used)
    @classmethod
    def is_monastery_finished(cls, obj):
        x, y = obj.get_pos()
        adjacent = [
            (x + 1, y - 1),
            (x + 1, y),
            (x + 1, y + 1),
            (x - 1, y - 1),
            (x - 1, y),
            (x - 1, y + 1),
            (x, y + 1),
            (x, y - 1)
        ]
        adj_cnt = 0

        for adj_pos in adjacent:
            if adj_pos in cls.objects_grid:
                adj_cnt += 1

        return adj_cnt == 8