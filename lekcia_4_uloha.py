print("ULOHA LEKCIA 4/1")
zakaznik = []
Meno = input("ZADAJ MENO: ")
try:
    vek = int(input("ZADAJ VEK: "))
except ValueError:
    print("PROSIM ZADAJ CISLO")
    vek = int(input("ZADAJ VEK: "))
try:
    zostatok = int(input("ZADAJ ZOSTATOK: "))
except ValueError:
    print("PROSIM ZADAJ CISLO")
    zostatok = int(input("ZADAJ ZOSTATOK: "))
cena_piva = int(5)
print("Aktualna cena piva je: ", cena_piva)
povolenie = True
if vek >= 18 and  zostatok >= cena_piva:
    povolenie = "NAKUP POVOLENY"
else:
    povolenie = "NAKUP ZAMIETNUTY"
print("povolenie nakupu piva: ", povolenie)
novy_zostatok = int(zostatok - cena_piva)
if povolenie == "NAKUP POVOLENY":
    print("Novy zostatok je - ", novy_zostatok)
else:
    print("Zostatok je - ", zostatok)
zakaznik.append({"Meno" : Meno, "Vek" : vek, "zostatok" : zostatok, "povolenie" : povolenie})
print(zakaznik)
print("Dakujeme za navstevu")


