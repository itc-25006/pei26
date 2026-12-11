
student_id = input("学生番号: ")
score = int(input("点数: "))
absence = int(input("欠席回数: "))
report = input("課題を提出しましたか(y/n): ")

result = "合格" if score >= 60 else "不合格"
attendance = "出席OK" if absence <= 3 else "出席不足"
submission = "提出済み" if report == "y" else "未提出"

print(f"学生番号{student_id}のテスト結果は{result}、出席状況は{attendance}、レポートは{submission}です。")
