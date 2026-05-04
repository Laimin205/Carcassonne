"""
Заготовка под дороги, города и монастыри

Хранит инфу про присоединения, id, наличие человека, щита, ресурса


"""

class GameObject:
    def __init__(self, obj_id, x_pos, y_pos):
        self._id = obj_id
        self._group_id = obj_id
        self._x_pos = x_pos
        self._y_pos = y_pos
        self._connect_to_grid = []
        self._bind_to_object = []
        self._status = "placed" # placed -> fully_connected -> finished

    def __repr__(self):
        temp = self.get_adjacent_id()
        return f"id: {self._id}, status: {self._status}, group: {self._group_id}, pos: ({self._x_pos}, {self._y_pos}), connects_to: {self._connect_to_grid}, binds with: {temp}"

    def get_pos(self):
        return self._x_pos, self._y_pos

    def get_id(self):
        return self._id

    def get_group_id(self):
        return self._group_id

    def set_group_id(self, new_id):
        self._group_id = new_id

    def get_grid_connection(self):
        return self._connect_to_grid

    def get_obj_binding(self):
        return self._bind_to_object

    def get_adjacent_groups(self):
        temp = []
        for obj in self._bind_to_object:
            temp.append(obj.get_group_id())
        return temp

    def get_adjacent_id(self):
        temp = []
        for obj in self._bind_to_object:
            temp.append(obj.get_id())
        return temp

    def bind_object(self, other):
        self._bind_to_object.append(other)

    def update_status(self):
        if self._status != "placed":
            print(f"{self._id} {self.get_pos()} fully_connected or finished")
            return True

        if len(self._bind_to_object) == len(self._connect_to_grid):
            self._status = "fully_connected"
            print(f"{self._id} {self.get_pos()} fully_connected")
            return True

        print(f"{self._id} {self.get_pos()} placed")
        return False

    def set_status(self, status = "finished"):
        self._status = status