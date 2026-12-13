
while True:
    print("\n===== آلة حاسبة Krimo =====")
    print("1 - الجمع")
    print("2 - الطرح")
    print("3 - الضرب")
    print("4 - القسمة")
    print("5 - خروج")

    choice = input("اختر العملية: ")

    if choice == "5":
        print("إلى اللقاء يا Krimo!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("اختيار غير صحيح!")
        continue

    num1 = float(input("أدخل الرقم الأول: "))
    num2 = float(input("أدخل الرقم الثاني: "))

    if choice == "1":
        print("النتيجة:", num1 + num2)
    elif choice == "2":
        print("النتيجة:", num1 - num2)
    elif choice == "3":
        print("النتيجة:", num1 * num2)
    elif choice == "4":
        if num2 != 0:
            print("النتيجة:", num1 / num2)
        else:
            print("لا يمكن القسمة على صفر!")

