def epochs_edit():
    epocha = 0
    choice_epoch = int(input("Enter epoc: "))
    if 0 < choice_epoch < 1000000:
        epocha += choice_epoch
    else:
        return choice(epocha=True, ai_models=False)
    return ai_model()

from modeli import class_return

def ai_model():
    name = ""
    while True:
        choice_ai_model = int(input('Введите от 1 до 3 (1-XOR, 2-OR, 3-AND): '))
        if choice_ai_model == 1:
            name = "XORNetwork"
            break
        elif choice_ai_model == 2:
            name = "ORNetwork"
            break
        elif choice_ai_model == 3:
            name = "ANDNetwork"
            break
        else:
            print("Введите от 1 до 3")
            continue
    return class_return(name)


def choice(epocha, ai_models):
    if epocha == True:
        return epochs_edit()
    elif ai_models == True:
        return ai_model()
