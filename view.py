from controller import choose_model, read_number, train_model


def choices():
    network = "XOR"
    menu = ("1 - обучить сеть\n"
            "2 - выбрать сеть\n"
            "3 - выйти"
            "\nВаш выбор: ")

    try:
        while True:
            print(f"\nТекущая сеть: {network}")
            choice = read_number(menu, 3)

            if choice == 1:
                epochs = read_number("Введите число эпох: ", 999_999)
                train_model(network, epochs)
            elif choice == 2:
                network = choose_model()
            else:
                return
    except (EOFError, KeyboardInterrupt):
        print()
