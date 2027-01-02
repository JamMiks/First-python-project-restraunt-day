first_number = float(input("Введите первое число: "))
znak = input("Введите любой допустимый математический оператор: ")
second_number = float(input("Введите второе число: "))


if znak == "+":
    print("Первое число: ", first_number, "\nОперация: ", znak, "\nВторое число: ", second_number, "\n\nРезультат: ", first_number + second_number)
elif znak == "-":
    print("Первое число: ", first_number, "\nОперация: ", znak, "\nВторое число: ", second_number, "\n\nРезультат: ", first_number - second_number)
elif znak == "/":
    if second_number == 0:
        print("Ошибка: на ноль делить нельзя")
    else:
        print("Первое число: ", first_number, "\nОперация: ", znak, "\nВторое число: ", second_number, "\n\nРезультат: ", first_number / second_number)
elif znak == "%":
    if second_number == 0:
        print("Ошибка: на ноль делить нельзя")
    else:
        print("Первое число: ", first_number, "\nОперация: ", znak, "\nВторое число: ", second_number, "\n\nРезультат: ", first_number % second_number)
elif znak == "//":
    if second_number == 0:
        print("Ошибка: на ноль делить нельзя")
    else:
        print("Первое число: ", first_number, "\nОперация: ", znak, "\nВторое число: ", second_number, "\n\nРезультат: ", first_number // second_number)
elif znak == "**":
    print("Первое число: ", first_number, "\nОперация: ", znak, "\nВторое число: ", second_number, "\n\nРезультат: ", first_number ** second_number)
elif znak == "*":
    print("Первое число: ", first_number, "\nОперация: ", znak, "\nВторое число: ", second_number, "\n\nРезультат: ", first_number * second_number)    
else:
    print("Ошибка")
