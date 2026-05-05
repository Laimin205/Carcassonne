"""
Заготовка под дороги, города и монастыри

Хранит инфу про присоединения, id, наличие человека, щита, ресурса


"""

class GameObject:
    def __init__(self, obj_id, x_pos, y_pos, connects_to):
        self._id = obj_id
        self._group_id = obj_id
        self._x_pos = x_pos
        self._y_pos = y_pos
        self._connect_to_grid = []
        self._bind_to_object = []
        self._status = "placed" # placed -> fully-connected -> finished

        self.create_from_list(connects_to)

    def create_from_list(self, connects_to):
        for side in connects_to:
            if side == 2:
                self._connect_to_grid.append((self._x_pos, self._y_pos - 1))
            elif side == 5:
                self._connect_to_grid.append((self._x_pos + 1, self._y_pos))
            elif side == 8:
                self._connect_to_grid.append((self._x_pos, self._y_pos + 1))
            elif side == 11:
                self._connect_to_grid.append((self._x_pos - 1, self._y_pos))

    def __repr__(self):
        temp = self.get_adjacent_id()
        return f"id: {self._id}, status: {self._status}, group: {self._group_id}, pos: ({self._x_pos}, {self._y_pos}), connects_to: {self._connect_to_grid}, binds with: {temp}"

    @property
    def pos(self):
        return self._x_pos, self._y_pos

    @pos.setter
    def pos(self, new_pos):
        x, y = new_pos
        self._x_pos = x
        self._y_pos = y

    @property
    def id(self):
        return self._id

    @property
    def group_id(self):
        return self._group_id

    @group_id.setter
    def group_id(self, new_group_id):
        self._group_id = new_group_id

    def get_grid_connection(self):
        return self._connect_to_grid

    def get_obj_binding(self):
        return self._bind_to_object

    def get_adjacent_groups(self):
        temp = []
        for obj in self._bind_to_object:
            temp.append(obj.group_id)
        return temp

    def get_adjacent_id(self):
        temp = []
        for obj in self._bind_to_object:
            temp.append(obj.id)
        return temp

    def bind_object(self, other):
        self._bind_to_object.append(other)

    @property
    def status(self):
        if len(self._bind_to_object) == len(self._connect_to_grid):
            self._status = "fully-connected"
        return self._status

    @status.setter
    def status(self, new_status):
        self._status = new_status

    @property
    def type(self):
        return self.__class__.__name__.upper()
