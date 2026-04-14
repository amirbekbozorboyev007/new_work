# Barcha FunSimple funksiyalari

def PowerA3(a, b, c, d, e):
    print(a**3, b**3, c**3, d**3, e**3)

def PowerA234(a, b, c, d, e):
    for x in [a, b, c, d, e]:
        print(x**2, x**3, x**4)

def MEAN(a, b, c, d):
    arith = (a + b + c + d) / 4
    geo = (a * b * c * d) ** 0.25
    print("O‘rtacha arifmetik:", arith)
    print("O‘rtacha geometrik:", geo)

def Triangle(a, b, c):
    p = a + b + c
    s = p / 2
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    print("Perimetr:", p)
    print("Yuzi:", round(area, 2))

def RectPS(x1, y1, x2, y2):
    w = abs(x2 - x1)
    h = abs(y2 - y1)
    print("Perimetr:", 2*(w+h))
    print("Yuzi:", w*h)

def DigitCountSum(n):
    s = str(n)
    print("Raqamlar soni:", len(s))
    print("Yig‘indisi:", sum(int(d) for d in s))

def InvertDigit(n):
    rev = int(str(n)[::-1])
    print("Teskari:", rev)
    return rev

def AddRightDigit(son, raqam):
    new = son * 10 + raqam
    print("Yangi son:", new)
    return new

# Test qilish
print("=== FunSimple1 ===")
PowerA3(1, 2, 3, 4, 5)

print("\n=== FunSimple4 ===")
Triangle(3, 4, 5)

print("\n=== FunSimple7 ===")
InvertDigit(9876)

print("\n=== FunSimple8 ===")
AddRightDigit(25, 9)