"""
Хранит список всех сущностей

Объединяет их, отслеживает завершение, завершает, подсчитывает баллы

Выставление мипла?
"""

from src.Road import Road
from src.City import City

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
    def create_cities(cls, tile):
        x, y = tile.get_pos()
        for connections in tile.get_cities():
            cls.to_be_updated.append(City(cls.cnt, x, y, connections))
            cls.cnt += 1
        cls.objects_list += cls.to_be_updated

    @classmethod
    def create_monasteries(cls, tile): ...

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
            used = {}
            cls.update_status_via_dfs(obj, used)

            print(f"---- checked {obj.get_type()}-group {obj.get_group_id()} : {used}")
            if len(set(used.values())) == 1 and list(used.values())[0] == "fully-connected":
                cls.set_finished_via_dfs(obj, set())
                print(f"---------- finished {obj.get_type()}-group {obj.get_group_id()} : {list(used.keys())}")

        if len(cls.to_be_updated) > 0:
            print()
        cls.to_be_updated = []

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