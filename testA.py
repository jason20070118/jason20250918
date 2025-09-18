# testA.py

# 第一部分：兩數運算
x = float(input("請輸入第一個數字: "))
y = float(input("請輸入第二個數字: "))

print("加法結果:", x + y)
print("減法結果:", x - y)
print("乘法結果:", x * y)

if y != 0:
    print("除法結果:", x / y)
else:
    print("除數不能為 0")

# 第二部分：三數平均
a = float(input("請輸入第一個數字: "))
b = float(input("請輸入第二個數字: "))
c = float(input("請輸入第三個數字: "))

average = (a + b + c) / 3
print("三個數字的平均值:", average)