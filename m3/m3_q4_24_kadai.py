# 変数a,bの値を変更して、出力結果が<class 'int'> <class 'str'>になるようにする
a = -1
b = -2

# type(d)が<class 'str'>になるのは、最初と二番目の条件分岐だけ。また、a / bは<class float>になるので、c = a + bである最初の条件分岐を実行する。
if a < 0 and b < 0 and a > b: # ここが実行される
    c = a + b
    d = '有効な数字ではありません'
elif ( a < 0 and b < 0 ) or a > b: 
    c = a / b
    d = '有効な数字ではありません'
elif ( a < 0 or b < 0) and a > b:
    c = a + b
    d = a > b
else: 
    c = a / b 
    d = a > b 

print(f'{type(c)} {type(d)}')