print("選擇轉換類型:")
print("1: 公里 > 英里")
print("2: 英里 > 公里")
print("3: 攝氏 > 華氏")
print("4: 華氏 > 攝氏")
print("5: 公斤 > 磅")
print("6: 磅 > 公斤")

choice = input("輸入選項: ")

if choice == "1":
    km = float(input("請輸入公里數: "))
    mile = km * 0.621371
    print(f"{km} 公里 = {mile:.2f} 英里")
elif choice == "2":
    mile = float(input("請輸入英里數: "))
    km = mile / 0.621371
    print(f"{mile} 英里 = {km:.2f} 公里")
elif choice == "3":
    c = float(input("請輸入攝氏溫度: "))
    f = (c * 9/5) + 32
    print(f"{c} 攝氏度 = {f:.2f} 華氏度")
elif choice == "4":
    f = float(input("請輸入華氏溫度: "))
    c = (f - 32) * 5/9
    print(f"{f} 華氏度 = {c:.2f} 攝氏度")
elif choice == "5":
    kg = float(input("請輸入公斤數: "))
    pound = kg * 2.20462
    print(f"{kg} 公斤 = {pound:.2f} 磅")
elif choice == "6":
    pound = float(input("請輸入磅數: "))
    kg = pound / 2.20462
    print(f"{pound} 磅 = {kg:.2f} 公斤")
else:
    print("無效選項")
