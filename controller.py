import ctypes

def read_number(prompt, maximum):
    while True:
        try:
            number = int(input(prompt))
            if 1 <= number <= maximum:
                return number
        except ValueError:
            pass

        print(f"Введите целое число от 1 до {maximum}")


def choose_model():
    from modeli import get_network_class
    names = ("XOR", "OR", "AND")
    number = read_number("Выберите сеть (1 XOR, 2 OR, 3 AND): ", 3)
    name = names[number - 1]
    get_network_class(f"{name}Network")
    return name


def train_model(name, epochs):
    from modeli import class_return, train_network
    network = class_return(f"{name}Network")
    return train_network(network,epochs)
class CommonList:
    def __init__(self):
        self._length = 0
        self._capacity = 1
        self._array = self.make_array(self._capacity)

    def __len__(self):
        return self._length

    def __getitem__(self, key):
        for i in range(self._length):
            current_key, value = self._array[i]

            if current_key == key:
                return value

        raise KeyError(key)

    def append_to_common_list(self, key, value):
        for i in range(self._length):
            current_key, old_value = self._array[i]

            if current_key == key:
                self._array[i] = (key, value)
                return

        if self._length == self._capacity:
            self._resize(2 * self._capacity)

        self._array[self._length] = (key, value)
        self._length += 1

    def _resize(self, new_capacity):
        new_array = self.make_array(new_capacity)

        for i in range(self._length):
            new_array[i] = self._array[i]

        self._array = new_array
        self._capacity = new_capacity

    def make_array(self, capacity):
        return (capacity * ctypes.py_object)()

    def __repr__(self):
        items = {}

        for i in range(self._length):
            key, value = self._array[i]
            items['key'] = hash(key)
            items['value'] = hash(value)

        return items

my_common_list = CommonList()
