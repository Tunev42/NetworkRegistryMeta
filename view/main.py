from model import modeli
from controller import controller

name = input("выберите нейросеть(XORNetwork, ANDNetwork, ORNetwork)\n")
epocha =int(input("введите сколько эпох надо для обучения"))
if epocha<0 or epocha>1000000:
    print("обучение эпох должна быть больше 0 но меньше 1000000")
print("начало обучение нейросети ")
a =modeli.learn()
if a:
    print("модель обучена")

