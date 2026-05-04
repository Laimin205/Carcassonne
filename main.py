import pygame as pg
from pprint import pprint

from src.Graphics import Graphics
from src.TileManager import TileManager
from src.GameObjectManager import GameObjectManager

pg.init()
TM = TileManager()
window = Graphics()

while True:
    # 1 - обработка событий
    for event in pg.event.get():
        window.handle_event(event)
        TM.handle_event(event, window)

        if event.type == pg.KEYDOWN and event.key == pg.K_F1:
            print("-" * 20)
            pprint(GameObjectManager.objects_grid)
            # pprint(GameObjectManager.objects_list)

    # 2 - обновление логики и параметров
    GameObjectManager.check_finished()

    # добавить сущность -> сначала на дорогах
    # создание сущностей из расположенного тайла
    # их объединение
    # их завершение
    # мб добавить менеджера сущностей


    # 3 - Отрисовка экрана и объектов
    window.draw()
    TM.draw(window)
    TM.draw_current_tile(window)
    pg.display.update()
