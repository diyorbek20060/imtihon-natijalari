natijalar = []
def qosh(ism, ball):
    natijalar.append({"ism": ism, "ball": ball})
def royxat():
    print("Talaba      | Ball")
    print("-" * 20)
    for t in natijalar:
        print(f"{t['ism']:<11} | {t['ball']}")
def ortacha_ball():
    if not natijalar:
        return 0
    return sum(t["ball"] for t in natijalar) / len(natijalar)
qosh("Ali", 85)
qosh("Vali", 62)
qosh("Sardor", 94)
royxat()
print(f"O'rtacha ball: {ortacha_ball():.2f}")