# 1.    Vytvořte dvě proměnné, "name" a "surname", a přiřaďte jim libovolná jména jako řetězcové hodnoty.
# 2.    Spojte proměnné "name" a "surname" do jedné proměnné "full_name" a oddělte je mezerou.
# 3.    Vypište hodnotu proměnné "full_name".
# 4.    Vytvořte proměnnou "language" a uložte do ní řetězec "Python".
# 5.    Získejte první znak z řetězce "language" a uložte jej do proměnné "character".
# 6.    Vytiskněte hodnotu proměnné "character".

name = "Pavol"
surname = "Petrech"
full_name = name + " " + surname
print(full_name)
language = "Python"
character = language[0]
print(character)

# 1.    Použijte **f-stringy** pro vytvoření řetězce "fstring_full_name", který bude obsahovat hodnoty proměnných "name" a "surname" oddělené mezerou.
# 2.    Vytiskněte proměnnou "fstring_full_name".
# 3.    Dále vytvořte proměnné "name" s hodnotou "Martin" a "age" s hodnotou 30.
# 4.    Spočítejte délku řetězce "name" a uložte ji do proměnné "name_length".
# 5.    Převeďte řetězec "name" na velká písmena a uložte ho do proměnné "name_upper".
# 6.    Pomocí f-stringu vytiskněte text ve formátu ""JMÉNO , vek: VĚK, pocet znaku: POČET_ZNAKŮ"", kde budou použity proměnné "name_upper", "age" a "name_length".
# 7.    Vypište stejný výstup jako v předchozím kroku, ale tentokrát použijte metodu ".format()".
# 8.    Nahraďte znak "T" v řetězci "name" znakem "M" a výsledek uložte do nové proměnné "new_name" a vytiskněte ji.

fstring_full_name = f"{name} {surname}"
print(fstring_full_name)
name = "Martin"
age = 30
name_lenght = (len(name))
name_upper = name.upper()
print(f"{name_upper} , vek: {age}, pocet znaku: {name_lenght}")
format = ("{}, vek:{}, pocet znaku:{}".format(name_upper, age, name_lenght))
print(format)
new_neme = name.replace ("t","m")
print(new_neme)

# 1.    Vypočítejte zaokrouhlení čísla 5.74 na jedno desetinné místo a uložte výsledek do proměnné "x".
# 2.    Vytiskněte proměnnou "x".
# 3.    Spočítejte 2 na třetí a uložte výsledek do proměnné "x1".
# 4.    Stejný výpočet proveďte znovu, ale tentokrát použijte vestavěnou funkci "pow()" a výsledek uložte do proměnné "x2".
# 5.    Vytiskněte obě proměnné, "x1" a "x2".
# 6.    Definujte tři proměnné: "x" s hodnotou 5, "y" s hodnotou 6 a "z" s hodnotou 10.
# 7.    Spočítejte "x + y - z" a výsledek uložte do proměnné "result".
# 8.    Umocněte "result" na druhou a výsledek uložte do "result2".
# 9.    Odečtěte od "result2" číslo 10 a uložte to do proměnné "result3".
# 10.   Vytiskněte postupně hodnoty všech tří proměnných: "result", "result2", a "result3".
x = round (5.74,1)
print(x)
x1 = 2**3
x2 = pow(2,3)
print(x1,"a",x2)
x = 5
y = 6
z = 10
result = x + y -z
result2 = (result)**2
result3 = (result2)-10
print(result)
print(result2)
print("palo1")









