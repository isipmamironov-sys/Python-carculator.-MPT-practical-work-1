"""
// !!!!!!!! name = "Анастасия Александровна" !!!!!!!!
age = 25
email = "bobibabu@onemail.com"
password = "1234qwer"

isNameNotNull = (name != "")
isAgeValid = 17<age<66
isDogInEmail = '@' in email
isPasswordLong = len(password) > 8

print(isNameNotNull, isAgeValid, isDogInEmail, isPasswordLong)

myList = [1, 5,'wad', 4]
myList.clear() # Очищает список
myList = [1, 5, 4, 5, 5, 8, 97, 3.4]
myList.append(98) # Добавляет элемент в конец
myList.insert(1, 9) # Добавляет элемент "9" по индексу "1" 
myList.extend([2344, 43]) # Добавляет несколько элементов
myList.remove(9) # Удаляет элемент 
myList.pop() # удаляет последний элемент
myList.sort() # Сортирует элементы в списке от меньшего к большему, не может сортировать переменные типа string
myList.reverse() # Переводачивает список
sortList = sorted(myList) # Сортирует список myList НЕ трогая исходный спимок, а записывая его в новый список sortList
len(myList) # Выводит длинну списка
print(myList[2]) # Выводит третий элемент списка
print (myList[-1]) # Выводит последний элемент списка
print(myList[:]) # Выводит копию списка
print(myList[::]) # Выводит копию списка
print(myList.copy()) # Выводит копию списка
print(myList[::2]) # Выводит элементы с шагом в 2 элемента колличество дроеточий не имеет смысла
print(myList[1::2]) # Выводит элементы с шагом в 2 элемента, пропуская первый колличество дроеточий не имеет смысла
print(myList[::-1]) # Выводит элементы с шагом -1 колличество дроеточий не имеет смысла
print(myList[5:]) # Выводит элементы пропуская все до 5 колличество дроеточий не имеет смысла
print(myList[:5]) # Выводит элементы пропуская последние 5 колличество дроеточий не имеет смысла
print(myList[::2]) # Выводит элементы с шагом в 2 элемента колличество дроеточий не имеет смысла
print(myList[-2:1:-1]) # Выводит элементы с предпоследнего до элемента с индексом 1 в обратном порядке колличество дроеточий не имеет смысла
myList[1] = 4 # Изменяет элемент с индексом "1" на "4"

notMyList = [[1,2,3],[4,5,6],[7,8,9]] # Список в списке
print(max(myList)) # Выводит максимальный элемент
print(min(notMyList)) # Выводит минимальный элемент
print(sum(myList)) # Выводит сумму всех переменных

print(myList*8) # Выводит список 8 раз
a, b, c = myList # Присвает первые 3 элемента a, b и c
a, *b, c = myList # a берёт первый элемент, b средний, c последний
a,_,b,_c = myList # Символ _ заставляет пропустить один по порядку элемент



print(myList)

while True:
    score = int(input("Введите количество баллов полученных студентом: "))

    if (score < 50):
        print("Эу, ишак, тебе на пересдачу")
        break
    elif (score < 70):
            print("Пойдёт, но можно лучше")
            break
    elif (score < 90):
            print("Хорошо, но не идеально. Тебе нужно стараться больше")
            break
    elif (score < 101):
           print("Отлично")
           break
    else:
        print("Пахнет враньём. Давай по новой")
"""

firstNumber = 2
secondNumber = 8

print(firstNumber ** secondNumber)

if (secondNumber & (secondNumber - 1) == 0 and secondNumber is not 0 and firstNumber is 2):
    firstNumber <<= secondNumber - 1



print(firstNumber)


