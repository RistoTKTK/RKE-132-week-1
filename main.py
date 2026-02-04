#greeting = "Hello, world!"

#print (greeting)

#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi.

#Algus

#Küsi kasutajalt eesnimi

#salvesta väärtus muutujasse first_name

#väljastab tervituse: "Hello, <eesnimi>!"

#lõpp

#first_name = input("enter your first name:")

#print("Hello, " + first_name + "!")

#f-string

#print(f"Hello, {first_name}!")

#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega.

first_name = input("enter your first name:")

last_name = input("enter your last name:")

print(f"Hello, {first_name} {last_name}!")