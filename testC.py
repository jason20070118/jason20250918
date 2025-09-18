# testC.py

print("請選擇要轉換的類型：")
print("1. 長度 (公里 ↔ 英里)")
print("2. 溫度 (攝氏 ↔ 華氏)")
print("3. 重量 (公斤 ↔ 磅)")

choice = input("請輸入選項 (1/2/3): ")

if choice == "1":
    km = float(input("請輸入公里數: "))
    mile = km * 0.621371
    print(km, "公里 =", mile, "英里")

    mile = float(input("請輸入英里數: "))
    km = mile / 0.621371
    print(mile, "英里 =", km, "公里")

elif choice == "2":
    celsius = float(input("請輸入攝氏溫度: "))
    fahrenheit = (celsius * 9/5) + 32
    print(celsius, "攝氏度 =", fahrenheit, "華氏度")

    fahrenheit = float(input("請輸入華氏溫度: "))
    celsius = (fahrenheit - 32) * 5/9
    print(fahrenheit, "華氏度 =", celsius, "攝氏度")

elif choice == "3":
    kg = float(input("請輸入公斤數: "))
    pound = kg * 2.20462
    print(kg, "公斤 =", pound, "磅")

    pound = float(input("請輸入磅數: "))
    kg = pound / 2.20462
    print(pound, "磅 =", kg, "公斤")

else:
    print("輸入錯誤，請重新執行程式！")
