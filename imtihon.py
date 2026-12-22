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
def eng_yuqori():
    return max(natijalar, key=lambda x: x["ball"])
qosh("Ali", 85)
qosh("Vali", 54)
qosh("Sardor", 94)
qosh("Madina", 78)
royxat()
print(f"O'rtacha ball: {ortacha_ball():.2f}")
top = eng_yuqori()
print(f"Eng yuqori natija: {top['ism']} ({top['ball']} ball)")