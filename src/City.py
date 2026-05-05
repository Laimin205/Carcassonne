from src.GameObject import GameObject

class City(GameObject):
    def __repr__(self):
        return "CITY~ " + super().__repr__()