list_data = {1, 9, 9, 1, 2, 7}

print(max(list_data) >= min(list_data) * 5)

month = ''
day = ''
for i in list_data[4:5]:
    month += str(i)
for i in list_data[-1:]:
    day += str(i)
print(f'{month:0>2}月{day:0>2}日')

list_a = []
for i in list_data:
    list_a.append(-i)
print(list_a)

list_b = []
list_c = list_data[::-1]
index = 0
