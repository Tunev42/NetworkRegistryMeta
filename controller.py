from modeli import class_return, get_network_class, train_network


def read_number(prompt, maximum):
    while True:
        try:
            number = int(input(prompt))
            if 1 <= number <= maximum:
                return number
        except ValueError:
            pass

        print(f"Введите целое число от 1 до {maximum}.")


def choose_model():
    names = ("XOR", "OR", "AND")
    number = read_number("Выберите сеть (1 - XOR, 2 - OR, 3 - AND): ", 3)
    name = names[number - 1]
    get_network_class(f"{name}Network")
    return name


def train_model(name, epochs):
    network = class_return(f"{name}Network")
    train_network(network, epochs)
