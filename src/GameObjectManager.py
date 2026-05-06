"""
GameObjectManager.py

Модуль, управляющий игровыми объектами (дороги, города, монастыри, поля)

Содержит класс GameObjectManager, который отвечает за:
    создание объектов на основе выставленных тайлов
    логическое связывание объектов между собой
    объединение объектов по связям в группы
    отслеживание завершенных стурктур
"""

from src.Tile import Tile
from src.GameObject import GameObject
from src.Road import Road
from src.City import City
from src.Monastery import Monastery

class GameObjectManager:
    """
    Глобальный менеджер игровых объектов

    Хранит все созданные объекты и их расположение, объединяет их в группы и отслеживает их состояние

    Обеспечивает:
      создание объектов из тайлов
      связывание соседних объектов
      проверку завершённости структур

    Attributes:
        objects_list (list[GameObject]): список всех объектов в порядке создания
        objects_grid (dict[tuple[int, int], GameObject])): все объекты, упорядоченные по позиции на игровом поле
        cnt (int): глобальный индекс объектов
        to_be_updated (list[GameObject]): список еще не обработанных за последний ход объектов
        monasteries (set[Monastery]): множество отслеживаемых монастырей
    """

    objects_list: list[GameObject] = []
    objects_grid: dict[tuple[int, int], list[GameObject]] = {}
    cnt: int = 0
    to_be_updated: list[GameObject] = []
    monasteries: set[GameObject] = set()

    @classmethod
    def create_objects_from_tile(cls, tile: Tile) -> None:
        """
        Создаёт игровые объекты на основе тайла

        Включает дороги, города и монастыри, после чего связывает новые объекты с уже существующими

        Args:
            tile (Tile): размещённый тайл
        """
        cls.create_roads(tile)
        cls.create_cities(tile)
        cls.create_monasteries(tile)
        cls.objects_list += cls.to_be_updated

        cls.bind_new_objects()

    @classmethod
    def create_roads(cls, tile: Tile) -> None:
        """
        Создаёт объекты дорог на основе тайла

        Args:
            tile (Tile): тайл, содержащий дороги
        """
        x, y = tile.pos
        for connections in tile.get_roads():
            cls.to_be_updated.append(Road(cls.cnt, x, y, connections))
            cls.cnt += 1

    @classmethod
    def create_cities(cls, tile: Tile) -> None:
        """
        Создаёт объекты городов на основе тайла

        Args:
            tile (Tile): тайл, содержащий города
        """
        x, y = tile.pos
        for connections in tile.get_cities():
            cls.to_be_updated.append(City(cls.cnt, x, y, connections, tile.bonus))
            cls.cnt += 1

    @classmethod
    def create_monasteries(cls, tile: Tile) -> None:
        """
        Создаёт объект монастыря, если он есть на тайле

        Args:
            tile (Tile): тайл
        """
        x, y = tile.pos
        if tile.is_monastery():
            cls.to_be_updated.append(Monastery(cls.cnt, x, y, []))
            cls.cnt += 1

    @classmethod
    def bind_new_objects(cls) -> None:
        """
        Связывает новые объекты с соседними на поле

        Проверяет пересечения соединений и объединяет объекты в общие группы
        """
        for obj in cls.to_be_updated:
            pos = obj.pos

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
    def spread_group(cls, obj: GameObject) -> None:
        """
        Рекурсивно объединяет объекты в одну группу

        Args:
            obj (GameObject): объект, с которого начинается распространение группы
        """
        adj_groups = set(obj.get_adjacent_groups())
        if len(adj_groups) == 0:
            return

        new_group_id = min(adj_groups)

        if len(adj_groups) == 1 or new_group_id == obj.group_id:
            obj.group_id = new_group_id
            return
        obj.group_id = new_group_id

        for obj in obj.get_obj_binding():
            cls.spread_group(obj)

    @classmethod
    def check_finished(cls) -> None:
        """
        Проверяет завершённость всех новых объектов за ход

        Обновляет статус дорог, городов и монастырей
        Также инициирует подсчёт очков завершённых структур
        """
        for obj in cls.to_be_updated:
            if obj.type == "MONASTERY":
                print(f"-------- placed {obj.type}-obj №{obj.group_id}")
                cls.monasteries.add(obj)
                continue

            used = {}
            cls.update_status_via_dfs(obj, used)

            print(f"---- placed {obj.type}-obj in group №{obj.group_id} : {used}")
            if len(set(used.values())) == 1 and list(used.values())[0] == "fully-connected":
                cls.set_finished_via_dfs(obj, set())
                print(cls.count_group_points(obj, list(used.keys())), end = " <")
                print(f"---------- finished {obj.type}-group №{obj.group_id} : {list(used.keys())}")

        cls.check_monasteries()

        if len(cls.to_be_updated) > 0:
            print()
        cls.to_be_updated = []

    @classmethod
    def check_monasteries(cls) -> None:
        """
        Проверяет завершённость всех монастырей

        Удаляет завершённые монастыри из отслеживания
        """
        finished_ones = set()
        for obj in cls.monasteries:
            if cls.is_monastery_finished(obj):
                print(cls.count_group_points(obj, []), end = " <")
                finished_ones.add(obj)

        for obj in finished_ones:
            print(f"---------- finished {obj.type}-obj №{obj.group_id}")

        cls.monasteries -= finished_ones

    @classmethod
    def count_group_points(cls, obj: GameObject, id_list: list[int]) -> int:
        """
        Считает очки группы объектов

        Args:
            obj (GameObject): объект, вычисливший свою группу
            id_list (list[int]): список идентификаторов объектов группы

        Returns:
            int: сумма очков группы
        """
        pos_list = [cls.objects_list[obj_id].pos for obj_id in id_list]
        bonus_list = [cls.objects_list[obj_id].bonus for obj_id in id_list]
        return obj.count_points(pos_list, bonus_list)

    @classmethod
    def update_status_via_dfs(cls, obj: GameObject, used: dict[int, str]) -> None:
        """
        Обходит связанный компонент объектов и собирает их статусы

        Args:
            obj (GameObject): текущий объект
            used (dict[int, str]): посещённые объекты и их статусы
        """
        if obj.id in used:
            return

        used[obj.id] = obj.status

        for adjacent_obj in obj.get_obj_binding():
            cls.update_status_via_dfs(adjacent_obj, used)


    @classmethod
    def set_finished_via_dfs(cls, obj: GameObject, used: set[int]) -> None:
        """
        Помечает связанный компонент объектов как завершённый

        Args:
            obj (GameObject): текущий объект
            used (set): множество идентификаторов посещённых объектов
        """
        if obj.id in used:
            return

        used.add(obj.id)
        obj.status = "finished"

        for adjacent_obj in obj.get_obj_binding():
            cls.set_finished_via_dfs(adjacent_obj, used)

    @classmethod
    def is_monastery_finished(cls, obj: GameObject) -> bool:
        """
        Проверяет завершённость монастыря

        Монастырь считается завершённым, если окружён 8 тайлами

        Args:
            obj (Monastery): объект монастыря

        Returns:
            bool: True, если монастырь завершён
        """
        x, y = obj.pos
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