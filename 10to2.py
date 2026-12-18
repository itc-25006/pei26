# 10進数で与えられたnを2進数に変換します。

n = int(input("10進数を入力してください: "))

result = ""

if n == 0:
    result = "0"
else:
    while n > 0:
        m = n % 2
        n = n // 2
        result = str(m) + result

print("2進数:", result)
