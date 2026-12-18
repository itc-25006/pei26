n = int(input("10進数を入力してください: "))

result = ""

if n == 0:
    result = "0"
else:
    while n > 0:
        m = n % 8
        n = n // 8
        result = str(m) + result

print("8進数:", result)
