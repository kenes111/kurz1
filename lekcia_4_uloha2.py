# Program určí a následně vypíše konečnou cenu na základě těchto kritérií:
# Plná cena jízdenky je 45 Kč.
# Cestující do 12 let jezdí zdarma.
# Cestující mladší 18 let má slevu 50%.
# Cestující nad 65 let mají 30% slevu.
# Zaměstnanci tramvajové služby mají slevu 80%.
# Zaměstnanci tramvajové služby nad 55 let mají jízdenku zdarma.

print("ZISTI CENU CESTOVNEHO LISTKA")
plna_cena  = 45
student_cena = plna_cena - float(45*50/100)
senior_cena = plna_cena - float(45*30/100)
zamestnanec_cena = plna_cena - float(45*80/100)
zdarma_cena = 0
try:
    vek = int(input("ZADAJ SVOJ VEK: "))
except ValueError:
    print("PROSIM ZADAJ CISLO")
    vek = int(input("ZADAJ SVOJ VEK: "))
zamestnanci = {"1" : "Jozo", "2" : "Fero", "3" : "Adam", "4" : "Milan" }
vztah = (input("Ak ste zamestnancom spolocnosti zadajte osobne cislo alebo pokracujete na dalsi krok: "))
if vztah in zamestnanci:
   print("Vitame ta", zamestnanci[vztah])
else:
   print("Osobne cislo", vztah, "sa nenachadza v databaze zamestnancov")
if vek < 12:
    print("Cena cestovneho listku je", zdarma_cena, "€")
elif vek >= 12 and vek < 18:
    print("Cena cestovneho listku je", student_cena, "€")
elif vek > 65:
    print("Cena cestovneho listku je", senior_cena, "€")
elif vek > 55 and vztah in zamestnanci:
    print(zamestnanci[vztah], "cena vasho listku je", zdarma_cena, "€")
elif vek <=55 and vztah in zamestnanci:
    print(zamestnanci[vztah], "cena vasho listku je", zamestnanec_cena, "€")
else:
    print("Cena cestovneho listku je", plna_cena, "€")

print("Dakujeme za navstevu")











