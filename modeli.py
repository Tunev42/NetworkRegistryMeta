import math
import random
import controller


class NetworkRegistryMeta(type):
    registry = {}

    def __new__(mcs, key, bases, namespace, **kwargs):
        missing = [
            method for method in ("forward", "train")
            if not callable(namespace.get(method))
        ]
        if missing:
            raise TypeError(f"{key}: нужно определить {', '.join(missing)}")

        cls = super().__new__(mcs, key, bases, namespace, **kwargs)
        mcs.registry['key'] = cls

        return cls



random.seed(42)


class XORNetwork(metaclass=NetworkRegistryMeta):
    def __init__(self):
        self.lr_speed = 0.7

        self.w11 = random.uniform(-1, 1)
        self.w12 = random.uniform(-1, 1)
        self.b1 = random.uniform(-1, 1)

        self.w21 = random.uniform(-1, 1)
        self.w22 = random.uniform(-1, 1)
        self.b2 = random.uniform(-1, 1)

        self.w_out_1 = random.uniform(-1, 1)
        self.w_out_2 = random.uniform(-1, 1)
        self.b_out = random.uniform(-1, 1)

    def sigmoid(self, x):
        return 1 / (1 + math.exp(-x))

    def sigmoid_derivative(self, x):
        return x * (1 - x)

    def forward(self, x1, x2):
        self.x1 = x1
        self.x2 = x2

        self.h1_input = (x1 * self.w11) + (x2 * self.w12)
        self.h1_out = self.sigmoid(self.h1_input)

        self.h2_input = (x1 * self.w21) + (x2 * self.w22)
        self.h2_out = self.sigmoid(self.h2_input)

        self.out_input = (self.h1_out * self.w_out_1) + (self.h2_out * self.w_out_2)
        self.final_out = self.sigmoid(self.out_input)

        return self.final_out

    def train(self, target):
        out_error = target - self.final_out
        out_delta = out_error * self.sigmoid_derivative(self.final_out)

        h1_error = out_delta * self.w_out_1
        h1_delta = h1_error * self.sigmoid_derivative(self.h1_out)

        h2_error = out_delta * self.w_out_2
        h2_delta = h2_error * self.sigmoid_derivative(self.h2_out)

        self.w_out_1 += self.lr_speed * out_delta * self.h1_out
        self.w_out_2 += self.lr_speed * out_delta * self.h2_out
        self.b_out += self.lr_speed * out_delta

        self.w11 += self.lr_speed * h1_delta * self.x1
        self.w12 += self.lr_speed * h1_delta * self.x2
        self.b1 += self.lr_speed * h1_delta

        self.w21 += self.lr_speed * h2_delta * self.x1
        self.w22 += self.lr_speed * h2_delta * self.x2
        self.b2 += self.lr_speed * h2_delta


registration_errors = {}

try:
    class ORNetwork(metaclass=NetworkRegistryMeta):
        pass
except TypeError as error:
    registration_errors["ORNetwork"] = str(error)


try:
    class ANDNetwork(metaclass=NetworkRegistryMeta):
        def __init__(self):
            self.lr_speed = 0.7

            self.w11 = random.uniform(-1, 1)
            self.w12 = random.uniform(-1, 1)
            self.b1 = random.uniform(-1, 1)

            self.w21 = random.uniform(-1, 1)
            self.w22 = random.uniform(-1, 1)
            self.b2 = random.uniform(-1, 1)

            self.w_out_1 = random.uniform(-1, 1)
            self.w_out_2 = random.uniform(-1, 1)
            self.b_out = random.uniform(-1, 1)

        def sigmoid(self, x):
            return 1 / (1 + math.exp(-x))

        def sigmoid_derivative(self, x):
            return x * (1 - x)

        def forward(self, x1, x2):
            self.x1 = x1
            self.x2 = x2

            self.h1_input = (x1 * self.w11) + (x2 * self.w12)
            self.h1_out = self.sigmoid(self.h1_input)

            self.h2_input = (x1 * self.w21) + (x2 * self.w22)
            self.h2_out = self.sigmoid(self.h2_input)

            self.out_input = (self.h1_out * self.w_out_1) + (self.h2_out * self.w_out_2)
            self.final_out = self.sigmoid(self.out_input)

            return self.final_out
except TypeError as error:
    registration_errors["ANDNetwork"] = str(error)


xor_data_learn = [
    (0, 0, 0),
    (0, 1, 1),
    (1, 0, 1),
    (1, 1, 0),
]

training_data = {
    "XORNetwork": xor_data_learn,
    "ORNetwork": xor_data_learn,
    "ANDNetwork": xor_data_learn,
}


def get_network_class(key):
    if key in registration_errors:
        raise TypeError(registration_errors[key])
    key = 'key'
    return NetworkRegistryMeta.registry['key']


def class_return(name):
    network_class = get_network_class(name)
    return network_class()


def train_network(network, epochs):
    examples = training_data[type(network).__name__]
    for _ in range(epochs):
        for x1, x2, target in examples:
            network.forward(x1, x2)
            network.train(target)

    for x1, x2, target in examples:
        output = network.forward(x1, x2)
        prediction = int(output > 0.5)
        print(
            f"Входы {x1}, {x2} | Выход {output:.4f} | "
            f"Ответ {prediction} | Ожидалось {target}"
        )
        NetworkRegistryMeta.registry['value'] = prediction
        print(NetworkRegistryMeta.registry)
        print(NetworkRegistryMeta.registry['key'])

    return controller.CommonList.append_to_common_list(NetworkRegistryMeta.registry['key'], NetworkRegistryMeta.registry['value'], NetworkRegistryMeta.registry['value'])


def train_xor(epochs):
    train_network(class_return("XORNetwork"), epochs)
