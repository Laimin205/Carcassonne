from src.GameObject import GameObject

class Road(GameObject):
    def __init__(self, obj_id, x_pos, y_pos, connects_to):
        super().__init__(obj_id, x_pos, y_pos)
        for side in connects_to:
            if side == 2:
                self._connect_to_grid.append((x_pos, y_pos - 1))
            elif side == 5:
                self._connect_to_grid.append((x_pos + 1, y_pos))
            elif side == 8:
                self._connect_to_grid.append((x_pos, y_pos + 1))
            elif side == 11:
                self._connect_to_grid.append((x_pos - 1, y_pos))

    def __repr__(self):
        return "ROAD~ " + super().__repr__()