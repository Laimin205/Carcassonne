"""
City.py

Модуль, содержащий класс города
"""
from src.GameObject import GameObject

class City(GameObject):
    """
    Класс города

    Представляет часть города, объединяемую с другими сегментами в единую структуру
    """
    def __repr__(self) -> str:
        return "CITY~ " + super().__repr__()