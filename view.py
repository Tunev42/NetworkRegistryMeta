from controller import choice

flag =True
def choices():
    epocha = False
    ai_models = False
    while flag:
        choises = int(input('введите 1 для выбора эпохи,2 для выбора нейросети,3 для завершения программы\n'))
        if choises == 1:
            epocha = True
            break
        elif choises == 2:
            ai_models =True
            break
        elif choises == 3:
            break
        else:
            print("выберите нормально")
            continue
    return choice(epocha, ai_models)