# Vazifa 1: Raqamlar yig'indisi



# son = int(input("Son kiriting: "))
#
# boluvchilar_yigindisi = 0
#
# for i in range(1, son):
#     if son % i == 0:
#         boluvchilar_yigindisi += i
#
# if boluvchilar_yigindisi == son:
#     print(f"{son} mukammal son ({' + '.join(str(i) for i in range(1, son) if son % i == 0)} = {son})")
# else:
#     print(f"{son} mukammal son emas")




# Vazifa 2: Mukammal son tekshirish


# son = int(input("Son kiriting: "))
#
# boluvchilar = []
#
# for i in range(1, son):
#     if son % i == 0:
#         boluvchilar.append(i)
#
# if sum(boluvchilar) == son:
#     boluvchilar_str = " + ".join(str(x) for x in boluvchilar)
#     print(f"{son} mukammal son ({boluvchilar_str} = {son})")
# else:
#     print(f"{son} mukammal son emas")
#

# Vazifa 3: ATM simulyatori


PIN = "1606"
urinish = 3
balans = 1000
Drag files here to add them to your repository
Or Файл не выбран

while urinish > 0:
    kiritilgan = input("PIN-kodni kiriting: ")
    if kiritilgan == PIN:
        print("Xush kelibsiz")
        break
    else:
        urinish -= 1
        print(f"Noto'g'ri PIN! Qolgan urinish: {urinish}")

if urinish == 0:
    print("Karta blokland")
else:
    while True:
        print("\n---- ATM ----")
        print("1. Balansni ko'rish")
        print("2. Pul kiritish")
        print("3. Pul yechish")
        print("4. Chiqish")

        tanlov = input("Amalni tanlang: ")

        if tanlov == "1":
            print(f"Sizning balansingiz: {balans} so'm")

        elif tanlov == "2":
            summa = int(input("Qancha pul kiritasiz? "))
            if summa > 0:
                balans += summa
                print("Pul qo'shildi")
            else:
                print("Noto'g'ri summa")

        elif tanlov == "3":
            summa = int(input("Qancha pul yechasiz? "))
            if 0 < summa <= balans:
                balans -= summa
                print("Pul berild")
            else:
                print("Yetarli mablag yoq")

        elif tanlov == "4":
            print("Dasturdan chiqildi. Rahmat")
            break

        else:
            print("Notogri tanlov")
