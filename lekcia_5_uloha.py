
# 1. pomocí cyklu for vypište čísla ze seznamu numbers, ale přeskočte záporná čísla
# 2. pomocí cyklu while vypište všechna jména, pokud narazíš na jméno 'Alice' cyklus ukonči
# 3. pomocí list comprehension vytvoř nový list, který bude obsahovat pouze prvky z 'random_codes', které obsahují 0
# Dobrovolny ukol pro pokrocile (nebude bodovan): Vypis všechny pod-seznamy s alespoň třemi po sobě jdoucími stejnými znaky v seznamu 'random_codes'
numbers = [1, 2, 4, -6, 7, 8, 100, -125, 11, 123]
names = ["Petr", "Ales", "Honza", "Lenka", "Andrea", "Alice"]
random_codes = ["1-okdsaaa", "0-nFnldd", "0-AA", "0-uwqqq", "2-ZSTh", "0-RKOcsxxx", "1-LwWtss", "0-cdKiddd", "2-KpAAaa", "3-sOdSxhcds"]
print("ULOHA 1")
for n in numbers:
    x = 0
    if n >= x:
        print(n)

kladne = [n for n in numbers if n>=0]
print(kladne)

print("ULOHA 2")
i = 0
while i < len(names):
    print(names[i])
    i += 1
    if names[i] == "Alice":
        break
print("ULOHA 3")
random_s_0 = [z for z in random_codes if "0" in z]
print(random_s_0)
print("ULOHA BONUS")

slova = []
for r in random_codes:
    zhoda_3znaky = False
    for letter in range(len(r) -2):
        if r[letter] == r[letter+1] == r[letter+2]:
            zhoda_3znaky = True
            slova.append(r)
print(slova)


