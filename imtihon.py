natijalar = []
def qosh(ism, ball):
    natijalar.append({"ism": ism, "ball": ball})
def royxat():
    print("Talaba      | Ball")
    print("-" * 20)
    for t in natijalar:
        print(f"{t['ism']:<11} | {t['ball']}")

qosh("Ali", 85)
qosh("Vali", 62)
qosh("Sardor", 94)
royxat()