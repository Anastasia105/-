# #ДЗ-3
# #1
# smthStr = str(input('Язык программирования: '))

# if smthStr == 'Python':
#   print('Верно')
# else:
#   print('Нет')

# #2
# num=int(input())
# omg1 = num // 10
# omg2 = num % 10

# if omg1==omg2:
#   print('ДА')
# else:
#   print('НЕТ')

# #3
# num1, num2, num3 = int(input()), int(input()), int(input())
# omg = 0

# if num1 % 2 == 0:
#     omg += 1
# else:
#     omg += 0
# if num2 % 2 == 0:
#     omg += 1
# else:
#     omg += 0
# if num3 % 2 == 0:
#     omg += 1
# else:
#     omg += 0

# print(omg)

# #4
# num = int(input())

# if 100 <= num <= 999:
#   print('ДА')
# else:
#   print('НЕТ')

# #5
# num1, num2, num3 = int(input()), int(input()), int(input())

# if num2 < num1 < num3 or num3 < num1 < num2:
#     print(num1)
# else:
#     if num1 < num2 < num3 or num3 < num2 < num1:
#         print(num2)
#     else:
#         print(num3)

# #6
# num = int(input())

# if 0**2 <= num <= 10**2:
#     if num == 0**2 or num == 1**2 or num == 2**2 or num == 3**2 or num == 4**2 or num == 5**2 or num == 6**2 or num == 7**2 or num == 8**2 or num == 9**2 or num == 10**2:
#         print("Число является полным квадратом")
#     else:
#         print("Число равно одному из: 0², 1², 2², …, 10², но НЕ является полным квадратом")
# else:
#     print("Число не равно одному из: 0², 1², 2², …, 10²")

# #7
# num = int(input())

# if num < 0:
#     print('Число отрицательное')
# elif num < 10 or num > 99:
#     print('Не является двузначным числом')
# else:
#     omg = str(num)
#     if omg == omg[::-1]:
#         print('Является палиндромом')
#     else:
#         print('Не является палиндромом')



# people = ["Tom", "Sam", "Bob"]
# i = 0

# while i < len(people):
#     print(people[i])
#     i += 1

# #ДЗ-6
# #1
# movies = ["Техасская резня бензопилой", "Зеленый слоник", "Tesis", "Груз 200", "500 дней лета"]

# print("Исходный список:", movies)

# movies.append("Пятница 13")

# print("После добавления:", movies)

# #2
# fruits = ["яблоко", "банан", "груша", "апельсин", "киви"]

# print("Первый элемент:", fruits[0])
# print("Последний элемент:", fruits[-1])
# print("Третий с конца:", fruits[-3])

# fruits[1] = "манго"

# print("Обновленный список:", fruits)

# #3
# numbers = [12, -5, 8, -3, 17, 0, -9, 4]

# positive_numbers = []
# negative_count = 0

# for num in numbers:
#     if num > 0:
#         positive_numbers.append(num)
#     if num < 0:
#         negative_count += 1

# print("Положительные числа:", positive_numbers)
# print("Количество отрицательных чисел:", negative_count)

# #4
# letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']

# print("Первые 4 элемента:", letters[:4])
# print("Со 2 по 6:", letters[1:6])
# print("Каждый второй:", letters[::2])
# print("В обратном порядке:", letters[::-1])

# #5
# shopping_list = []

# shopping_list.append("хлеб")
# shopping_list.append("молоко")
# shopping_list.append("яйца")
# shopping_list.insert(1, "сыр")
# shopping_list.remove("молоко")

# removed = shopping_list.pop()

# print("Удалённый элемент:", removed)
# print("Итоговый список:", shopping_list)

# #6
# names = ["Анна", "Иван", "Мария", "Иван", "Олег", "Иван"]

# if "Иван" in names:
#     names.remove("Иван")

# count = names.count("Иван")

# print("Сколько осталось Иван:", count)
# print("Обновленный список:", names)

# #7
# words = ["гитара", "альбом", "банка", "ёжик", "вода"]

# words.sort()
# print("По алфавиту:", words)

# words.sort(reverse=True)
# print("По убыванию:", words)

# words.sort(key=str.lower)
# print("Без учета регистра:", words)

# #8
# words = ["кот", "собака", "тигр", "лось", "слон", "заяц"]
# result = list(filter(lambda word: len(word) > 4, words))

# print(result)

# #9
# nums = [15, 7, 23, 42, 8, 11]

# print("Минимальное число:", min(nums))
# print("Максимальное число:", max(nums))
# print("Сумма чисел:", sum(nums))

# sorted_nums = sorted(nums)

# print("Отсортированный список:", sorted_nums)

# #10
# students = [
#     {"name": "Alice", "grade": 85},
#     {"name": "Bob", "grade": 60},
#     {"name": "Charlie", "grade": 95},
#     {"name": "Diana", "grade": 78},
#     {"name": "Eve", "grade": 55}
# ]

# print("Студенты с оценкой выше 70:")

# for student in students:
#     if student["grade"] > 70:
#         print(student["name"])

# best_student = max(students, key=lambda s: s["grade"])

# print("Студент с максимальной оценкой:", best_student["name"])

# sorted_students = sorted(students, key=lambda s: s["grade"], reverse=True)

# names = []

# for student in sorted_students:
#     names.append(student["name"])

# print("Имена по убыванию оценок:", names)