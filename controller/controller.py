from view import view
from model import modeli

def epochs_edit(choice_epoch, epocha):
    if 0 < choice_epoch > 1000000:
        epocha += choice_epoch
    else:
        return choice()
    return epocha


def ai_model(name):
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
    return name


def choice():
    if view.epocha == True:
        return epochs_edit(int(input("Enter epoc: ")), epocha = 0)
    elif view.ai_model == True:
        return ai_model()

