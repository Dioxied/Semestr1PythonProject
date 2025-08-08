print("------Task 1------")
a, b = int(input()), int(input())
if a < b:
    print(a)
else:
    print(b)

print("------Task 2------")
name, age = input(), int(input())
if age >= 18:
    print(f"Добрый вечер, {name}! Вы совершеннолетний, поздравляем!")
else:
    print(f"Привет, {name}! Приносим извинения, но вы не можете гулять после 22:00")

print("------Task 3------")
a, b, c = input(), input(), input()
if a == "Python":
    print(1)
elif b == "Python":
    print(2)
else:
    print(3)

print("------Task 4------")
a, b, c = int(input()), int(input()), int(input())
if a == b:
    print(c)
elif a == c:
    print(b)
elif b == c:
    print(a)
else:
    print("Ошибка")

print("------Task 5------")
a = int(input())
if 999 < a < 10000:
    print("Успешно")
else:
    print("Неудача")

print("------Task 6------")
a = int(input())
if a < 0 or a > 23:
    print("Ошибка")
elif 7 <= a <= 10:
    print("Пора вставать!")
else:
    print("Ты проспал!")

print("------Task 7------")
a = int(input())
if 0 <= a <= 7:
    print("Ночь")
elif 7 < a <= 11:
    print("Утро")
elif 12 <= a < 17:
    print("День")
elif 17 <= a <= 23:
    print("Вечер")
else:
    print("Ошибка")

print("------Task 8------")
a = input()
if a == "Лето":
    print("Тополинный пух, жара, июль")
elif a == "Зима":
    print("Снеговик, снежки и горка")
elif a == "Осень":
    print("Пора в школу!")
elif a == "Весна":
    print("Весенняя капель")
else:
    print("Ошибка")

print("------Task 9------")
a = int(input())
if a == 1 or a == 2 or a == 12:
    print("К холодам вам не привыкать")
elif a == 3 or a == 4 or a == 5:
    print("Подснежник")
elif a == 6 or a == 7 or a == 8:
    print("Вы родились летом")
elif a == 9 or a == 10 or a == 11:
    print("Я тоже люблю осенний листопад")
else:
    print("Ошибка")

print("------Task 10------")
a = int(input())
if (a%4==0 and a%100!=0)or a%400==0:
    print("Вы случайно родились не 29 февраля?")
else:
    print("Ничего необычного")

print("------Task 11------")
a = int(input())
if a == 0:
    print("Нулевое число")
elif a < 0:
    if a %2 == 0:
        print("Отрицательное четное число")
    else:
        print("Отрицательное нечетное число")
elif a > 0:
    if a % 2 == 0:
        print("Положительное четное число")
    else:
        print("Положительное нечетное число")

print("------Task 12------")
a = int(input())
if a < 0 or a > 999:
    print("Ошибка")
elif a < 10:
    print("Цифра")
elif a < 100:
    print("Двузначное")
elif a < 1000:
    print("Трехзначное")

print("------Task 13------")
a, b, c, d = int(input()), int(input()), int(input()), int(input())
if a < 1 or a > 8 or b < 1 or b > 8 or c < 1 or c > 8 or d < 1 or d > 8:
    print("Ошибка")
else:
    print('YES' if (a-c==1 or c-a==1 or a==c) and (b-d==1 or d-b==1 or d==b) else 'NO')

print("------Task 14------")
x, y, c, d = int(input()), int(input()), int(input()), int(input())
if a < 1 or a > 8 or b < 1 or b > 8 or c < 1 or c > 8 or d < 1 or d > 8:
    print("Ошибка")
else:
    a=max(x,c)-min(x,c)
    b=max(y,d)-min(y,d)
    if a==b:
        print("YES")
    elif x==c or y==d:
        print('YES')
    else:
        print('NO')


print("------Task 15------")
a, b, c, d = int(input()), int(input()), int(input()), int(input())
if a < 1 or a > 8 or b < 1 or b > 8 or c < 1 or c > 8 or d < 1 or d > 8:
    print("Ошибка")
else:
    a=max(a,c)-min(a,c)
    b=max(b,d)-min(b,d)
    if (a==1 and b==2)or(a==2 and b==1):
        print('YES')
    else:
        print('NO')

print("------Task 16------")
a,b,c=int(input()),int(input()),int(input())
if a+b>c and a+c>b and c+b>a:
    print('YES')
else:
    print('NO')