import random

balance = 250

def menu():
    print("-----Case opening-----")
    print(f"Баланс: {balance}$")
    print("1. Открыть кейс - 50$")
    print("2. Выход")
    print("3. Режим Double or Nothing")

case_awards = [25, 50, 100, 250]

def random_awards():
    return random.choice(case_awards)


while True:
    try:
        menu()
        users_choose = int(input("Выберите действие: "))
        if users_choose not in [1, 2, 3]:
            print("Такого действия нет!")
            continue
        elif users_choose == 1 and balance >= 50:
            award = random_awards()
            print("Вы открыли кейс!")
            print(f"Вы получили: {award}$")
            balance -= 50
            balance += award
            print(f"Ваш баланс: {balance}$")
        elif balance < 50 and users_choose == 1:
            print("Недостаточно денег :(")
            break
        elif users_choose == 2:
            print("Выход.....")
            break
        elif users_choose == 3:
            double_or_nothing_awards = [1, 2]


            def random_win():
                return random.choice(double_or_nothing_awards)


            print("Вы выбрали режим Double or Nothing!")
            print("При открытии кейса вы либо удвоите свой баланс либо потеряете все и игра закончится!")
            user2choice = int(input("Нажмите 1 чтобы открыть кейс или 2 тобы вернуться в меню:  "))
            if user2choice == 1:
                print("Открытие кейса...")
                random_win()
                if random_win == 1:
                    print("Вы выиграли ваш баланс удваивается!")
                    balance *= 2
                    print(f"Выш баланс: {balance}")
                    continue
                elif random_win() == 2:
                    print("Вы проиграли :(")
                    balance = 0
                    print(f"Ваш баланс: {balance}")
                    print("Игра окончена......")
                    break
            elif user2choice == 2:
                print("Выход в главное меню....")
                continue
            elif user2choice not in [1, 2]:
                print("Такой функции нет!")
                continue
    except ValueError:
        print("Ввод должен быть числом :(")
        continue









