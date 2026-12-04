#Задание 5
class Streamer:
    def __init__(self, nickname, subscribers, donates):
        self.nickname = nickname
        self.subscribers = subscribers
        self.donates = donates  # список чисел

    def to_line(self):
        donates_str = ",".join(str(d) for d in self.donates)
        return f"{self.nickname};{self.subscribers};{donates_str}"


def streamer_from_line(line):
    nickname, subscribers, donates_str = line.strip().split(";")
    if donates_str == "":
        donates = []
    else:
        donates = [int(d) for d in donates_str.split(",")]
    return Streamer(nickname, int(subscribers), donates)


#Задание 6
def save_to_file(objects, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for obj in objects:
            f.write(obj.to_line() + "\n")


def load_from_file(filename):
    objects = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                objects.append(streamer_from_line(line))
    except FileNotFoundError:
        print("Файл не найден, начинаем с пустого списка.")
    except ValueError:
        print("Ошибка в формате данных.")
    return objects


#Задание 1
try:
    a = int(input("Введи первое число: "))
    b = int(input("Введи второе число: "))
    print("Результат:", a / b)
except ValueError:
    print("Введено не число!")
except ZeroDivisionError:
    print("На ноль делить нельзя!")


#Задание 2
try:
    x = int(input("Введи число: "))
    print("10 /", x, "=", 10 / x)
except ValueError:
    print("Это не число!")
except ZeroDivisionError:
    print("На ноль делить нельзя!")
else:
    print("Всё прошло хорошо.")
finally:
    print("Программа завершена.")


#Задание 3
with open("hello.txt", "w", encoding="utf-8") as f:
    f.write("Привет\n")
    f.write("Как дела?\n")
    f.write("Пока\n")

with open("hello.txt", "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
print(lines)
real_lines = [x for x in lines if x != ""]
print("Строк в файле:", len(real_lines))


#Задание 4
with open("hello.txt", "a", encoding="utf-8") as f:
    f.write("Ещё одна строка\n")

with open("hello.txt", "r", encoding="utf-8") as f:
    print(f.read())


#Задание 7
streamers = [
    Streamer("GolubKin", 1200, [500, 150]),
    Streamer("FrostMiron", 850, [200, 300, 100]),
    Streamer("LunaPlay", 2000, []),
]

save_to_file(streamers, "data.txt")
streamers = []

loaded = load_from_file("data.txt")
for s in loaded:
    print(f"Стример: {s.nickname}")
    print(f"Подписчики: {s.subscribers}")
    print(f"Всего донатов: {sum(s.donates)}")
    avg = sum(s.donates) / len(s.donates) if s.donates else 0
    print(f"Средний донат: {avg:.1f}\n")