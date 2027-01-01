rubls = float(input("Введите сумму в рублях: "))
kurs = float(input("Введите курс доллара: "))
d = rubls // kurs
c = rubls % kurs
print("Можно купить: ",d , '$', " | ", "Остаток: ", round(c,2) , "руб.")
