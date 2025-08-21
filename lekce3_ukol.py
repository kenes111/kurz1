

# 1: Přidej do proměnné 'books' 2 libovolné knihy, údaje mohou být libovolné. Vypiš list.

# 2. Změň cenu jedné libovolné knihy. Vypiš list.

# 3. Odstraň nějakou knihu. Vypiš list.

# 4. Vypiš celkový počet knih v listu.

# Bonusový úkol (dobrovolné): Přidej 1 knihu pomocí uživatelského vstupu (https://www.w3schools.com/python/ref_func_input.asp)

books = [
    {
        "name": "Pán prstenů: Společenstvo prstenu",
        "price": 500,
        "author": "J.R.R. Tolkien",
        "publication_year": 1954,
    }
]
books.append(
    {"name" : "Harry Potter: Kamen Mudrcov"  ,
     "price" : 10 ,
     "author" : "Joanne K. Rowling" ,
     "publication_year" : 2000,},)
books.append(
    {"name" : "Harry Potter:  Ohnivy pohar"  ,
     "price" : 20 ,
     "author" : "Joanne K. Rowling" ,
     "publication_year" : 2005,} )
for item in books:
    print(item)
books[0].update({"price": 50})
for item in books:
    print(item)
books.remove(books[1])
for item in books:
    print(item)
print ("Update your books...")
x = input("ENTER TITLE:")
w = input("PRICE:")
y = input("AUTHOR:")
z = input("PUBLICATION YEAR:")
books.append({"name": x, "price": w, "author": y, "publication_year": z})
print("YOUR UPDATED BOOKLIST")
for item in books:
    print(item)
print("THANK YOU")








