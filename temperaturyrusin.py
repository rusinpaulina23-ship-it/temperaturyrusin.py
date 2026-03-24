tryb = input().upper()
temp = float(input())

if tryb == "C":
    print(temp * 1.8 + 32)
elif tryb == "F":
    print((temp - 32) / 1.8)
