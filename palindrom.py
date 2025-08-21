palindrom = input("Zadaj palindrom")
palindrom = palindrom.lower()
palindrom = palindrom[::-1]
if palindrom == palindrom[::-1]:
    print("ano je")
else:
    print("nieje")
