"""
Road.py

Модуль, содержащий класс дороги
"""
from src.GameObject import GameObject

class Road(GameObject):
    """
    Класс дороги

    Представляет сегмент дороги, который может соединяться с другими дорогами на соседних тайлах
    """

    def __repr__(self) -> str:
        return "ROAD~ " + super().__repr__()