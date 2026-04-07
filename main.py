# To Do App
# Task qo‘shish  Tasklarni ko‘rish  Taskni bajarildi qilish  Taskni o‘chirish

from datetime import datetime
import json

tasklar = []


def save_tasks():
    with open("tasks.json", "w") as f:
        json.dump(tasklar, f, indent=4)


def load_tasks():
    global tasklar
    try:
        with open("tasks.json", "r") as f:
            tasklar = json.load(f)
    except:
        tasklar = []


class ToDoApp:

    load_tasks()

    def task_qoshish():
        global tasklar

        user = input("Vazifa yozing: ")

        while user == "":
            user = input("Iltimos vazifa yozing: ")

        # allowed = "0123456789.,"

        while True:
            deadline_user = input(
                "Sanani YYYY-OO-KK formatda kiriting (masalan: 2026-04-07): ")

            while deadline_user == "":
                deadline_user = input(
                    "Iltimos, sanani YYYY-OO-KK formatda kiriting (masalan: 2026-04-07): ")

            try:
                user_date = datetime.strptime(deadline_user, "%Y-%m-%d")
                user_date = user_date.date()

                today = datetime.now().date()

                if user_date < today:
                    print("Muddat bugungi kundan oldin bo\'lishi mumkin emas")
                    continue

                break

            except ValueError:
                continue

        priority = input(
            "Ustuvorlik kiriting (yuqori, orta, kichik): ").lower()

        while priority == "":
            priority = input(
                "Ustuvorlik kiriting (yuqori, orta, kichik): ").lower()

        while priority != "yuqori" and priority != "orta" and priority != "kichik":
            print("Notogri tanlov")
            priority = input(
                "Ustuvorlik kiriting (yuqori, orta, kichik): ").lower()

        # while user == "" or deadline_user == "" or priority == "":
        #     user = input("Task yozing: ")
        #     deadline_user = input("deadline kiriting: ")
        #     priority = input("priority kiriting (high, medium, low): ").lower()

        tasklar.append({"title": user, "done": "Bajarilmadi",
                        "deadline": deadline_user, "priority": priority})

        save_tasks()

    def task_korish():
        global tasklar
        for i, v in enumerate(tasklar):
            print(i, v["title"], v["done"],
                  v["deadline"], v["priority"], end="")
            print()

    def task_bajar():
        global tasklar
        index = int(input("Indexni kiriting: "))
        try:
            tasklar[index]["done"] = 'Bajarildi'
        except IndexError:
            print("Nimadir xato")
        save_tasks()

    def task_ochir():
        global tasklar
        index = int(input("Indexni kiriting: "))
        try:
            tasklar.pop(index)
        except IndexError:
            print("Index xato")

        save_tasks()

    def task_qidir():
        global tasklar
        search = input("Vazifa qidiring: ")
        topish = False

        for task in tasklar:

            if search in task["title"]:
                print(task["title"], task["done"],
                      task["deadline"], task["priority"])
                topish = True

        if not topish:
            print("Ma\'lumot topilmadi!~")

    def task_edit():
        global tasklar
        try:
            index = int(input("Task index: "))

            if index < 0 or index >= len(tasklar):

                print("Bunday index yo\'q")
                return

            user = input("yangi vazifa yozing: ")
            deadline_user = input("yangi deadline kiriting: ")
            priority = input(
                "yangi ustuvorlik kiriting (yuqori, orta, kichik): ").lower()

            tasklar[index]["title"] = user
            tasklar[index]["deadline"] = deadline_user
            tasklar[index]["priority"] = priority

            print("Task yangilandi")

        except ValueError:
            print("Index topilmadi, iltimos yana urinib ko\'ring.")

        save_tasks()

    while True:
        jami_tasklar = len(tasklar)
        bajarilgan = 0
        bajarilmagan = 0

        for task in tasklar:

            if task["done"] == "Bajarildi":
                bajarilgan += 1
            elif task["done"] == "Bajarilmadi":
                bajarilmagan += 1
            else:
                print("XATO!")

        print()
        print("********")
        print(f"Jami_tasklar: {jami_tasklar} ta")
        print(f"Bajarilgan {bajarilgan} ta")
        print(f"Bajarilmagan {bajarilmagan} ta")
        print("********")

        print("*********")
        print("1-Vazifa qo\'shish")
        print("2-Vazifalarni ko\'rish")
        print("3-Vazifa bajarildi qilish")
        print("4-Vazifa o\'chirish")
        print("5-Vazifa qidirish")
        print("6-Tahrirlash")
        print("7-Chiqish")
        print("*********")

        tanlov = input("Tanlang: ")

        if tanlov == "1":
            task_qoshish()
        elif tanlov == "2":
            task_korish()
        elif tanlov == "3":
            task_bajar()
        elif tanlov == "4":
            task_ochir()
        elif tanlov == "5":
            task_qidir()
        elif tanlov == "6":
            task_edit()
        elif tanlov == "7":
            break
        else:
            print("Noto'g'ri tanlov!")
