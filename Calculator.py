print("Добро пожаловать в калькулятор!")

while (True):
    try:
        firstNumber = float(input("Введите первое число: "))
        break
    except:
        input("Введено не верное значение. Для продолжения нажмите Enter")

while (True):
    while (True):
        if (firstNumber - int(firstNumber) == 0):
            firstNumber = int(firstNumber)
        print("Первое число = ", firstNumber)
        try:
            secondNumber = float(input("Введите второе число: "))
            if (secondNumber - int(secondNumber) == 0):
                 secondNumber = int(secondNumber)
            break
        except:
            input("Введено не верное значение. Для продолжения нажмите Enter")

    while (True):
        operation = input("Введите знак нужной операции (+, -, *, /, //, %, ^): ")

        if (operation == '+'):
            print(firstNumber, " + ", secondNumber, " = ", firstNumber + secondNumber)
            firstNumber += secondNumber
            break

        elif (operation == '-'):
                print(firstNumber, " - ", secondNumber, " = ", firstNumber - secondNumber)
                firstNumber -= secondNumber
                break

        elif (operation == '*'):
                try: 
                    if (secondNumber & (secondNumber - 1) == 0 and secondNumber is not 0 and firstNumber is not 1):
                        print(firstNumber, " * ", secondNumber, " = ", firstNumber << (secondNumber // 2 - 1))
                        firstNumber <<= secondNumber // 2 - 1 

                except:
                    print(firstNumber, " * ", secondNumber, " = ", firstNumber * secondNumber)
                    firstNumber *= secondNumber
                break

        elif (operation == '/'):
                if(secondNumber != 0):
                    try: 
                        if (secondNumber & (secondNumber - 1) == 0 and secondNumber is not 0 and firstNumber & (firstNumber - 1) == 0):
                            print(firstNumber, " / ", secondNumber, " = ", firstNumber >> secondNumber / 2)
                            firstNumber >>= secondNumber // 2

                    except:
                        print(firstNumber, " / ", secondNumber, " = ", firstNumber / secondNumber)
                        firstNumber /= secondNumber
                    break

                else:
                     print("На ноль делить нельзя, выберете другую операцию")

        elif (operation == "//"):
                if(secondNumber != 0):
                    try: 
                        if (secondNumber & (secondNumber - 1) == 0 and secondNumber is not 0 and firstNumber & (firstNumber - 1) == 0):
                            print(firstNumber, " // ", secondNumber, " = ", firstNumber >> secondNumber // 2)
                            firstNumber >>= secondNumber // 2

                    except:
                        print(firstNumber, " // ", secondNumber, " = ", firstNumber // secondNumber)
                        firstNumber //= secondNumber
                    break

                else:
                     print("На ноль делить нельзя, выберете другую операцию")

        elif (operation == '%'):
                if(secondNumber != 0):
                    print(firstNumber, " % ", secondNumber, " = ", firstNumber % secondNumber)
                    firstNumber %= secondNumber
                    break

                else:
                    print("На ноль делить нельзя, выберете другую операцию")

        elif (operation == "^"):
                try: 
                    if (secondNumber & (secondNumber - 1) == 0 and secondNumber is not 0 and firstNumber is 2):
                        print(firstNumber, "^", secondNumber, " = ", firstNumber << (secondNumber - 1))
                        firstNumber <<= secondNumber - 1

                except:
                    print(firstNumber, "^", secondNumber, " = ", firstNumber ** secondNumber)
                    firstNumber **= secondNumber
                break

        else:
              input("Введено неверное значение. Для продолжения нажмите Enter")