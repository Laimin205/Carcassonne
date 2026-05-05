from src.GameObject import GameObject

class Road(GameObject):
    def __repr__(self):
        return "ROAD~ " + super().__repr__()