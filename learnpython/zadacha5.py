price_towar = float(input("Введите стоимость покупки: "))
if price_towar < 2000:
    skidka = 0
elif price_towar >= 2000 and 5000:
    skidka = 5
elif price_towar > 5000:
    skidka = 10
summa = (price_towar / 100) * skidka
print("Первоначальная стоимость:", price_towar, "\nСкидка: ", skidka, "%", "\nЭкономия: ", summa, "\nИтого: ", price_towar - summa)