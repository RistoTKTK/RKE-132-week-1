#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi

#Algus
#küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervituse: "Hello, <eesnimi>"
#Lõpp

#first_name = input("Enter your first name")
#print ("Hello," + first_name + "!")
#print(f"Hello, {first_name}!")

#tehke nii, et programm ei küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ja tervitaks teda nime ja perekonnanimega.

#Algus
#Küsi kasutajalt eesnimi
#Küsi kasutajalt perekonnanimi
#Salvesta väärtused muutujatesse first_name, last_name
#Väljastab tervituse: "Hello, <eesnimi>, <perekonnanimi>"
#Lõpp

first_name = input("Enter your first name")
last_name = input("Enter your last name")
print(f"Hello, {first_name} {last_name}!")