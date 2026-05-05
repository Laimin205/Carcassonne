"""
Monastery.py

Модуль, содержащий класс монастыря
"""
from src.GameObject import GameObject

class Monastery(GameObject):
    """
    Класс монастыря

    Представляет одиночный объект, завершение которого определяется наличием соседних тайлов
    """
    def __repr__(self) -> str:
        return "Monastery~ " + super().__repr__()