from model import modeli
flag =True
epocha = False
ai_model =False
while flag:
    choises = int(input('введите 1 для выбора эпохи,2 для выбора нейросети,3 для завершения программы\n'))
    if choises == 1:
        epocha = True
        break
    elif choises == 2:
        ai_model =True
        break
    elif choises == 3:
        break
    else:
        print("выберите нормально")
        continue
