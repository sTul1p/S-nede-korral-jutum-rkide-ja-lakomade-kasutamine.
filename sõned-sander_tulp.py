#Ül 1.

a = 1
b = "a\n"
while a < 3:          # Tsükkel töötab seni, kuni a < 3
    print(b)          # Väljastab stringi b (sisaldab 'a' ja reavahetust)
    a += 1            # Suurendab a väärtust ühe võrra

    
#Ül 2.

b = "'Tere!'"
c = '"Head aega!"'
print(b)              # Väljastab tervituse
print("\n")           # Lisab tühja rea
print(c)              # Väljastab hüvastijätu

#Ül 3.

a = "Tere"
b = "Tore"
lause = a * 3 + "\\" + b  # Korrutab 'Tere' kolm korda ja lisab '\' ning 'Tore'
print(lause)

#Ül 4.

nimi = "loomariik"
print(nimi[0] + nimi[-1])  # Väljastab esimese ja viimase tähe

#Ül 5.

nimi1 = "Paide"
nimi2 = "Türi"
print("Tere,"[0], nimi1[-5], nimi2, "!")  # Väljastab 'T P Türi !'

#Ül 6.

a = "A"
b = 1
while b < 3:
    print(a, end=" ")  # Väljastab 'A' samale reale
    b += 1

#Ül 7.

a = 10
b = 2
print(a > b)          # Kontrollib, kas a on suurem kui b

#Ül 8.

a = 10
b = 2
print(a != b and b > 10)   # Kontrollib kahte tingimust korraga
print(b == a or a >= 0)    # Kontrollib, kas vähemalt üks tingimus on tõene

#Ül 9.

from tkinter import *
raam = Tk()
raam.title("Tühi tahvel")
tahvel = Canvas(raam, width=600)

tahvel.create_rectangle(50,70,100,100, width=2, outline="blue")  # Joonistab sinise ristküliku
tahvel.create_text(50,50, text="Tere!")                           # Lisab teksti
tahvel.create_polygon(100,100,150,150,200,100, fill="red", outline="black")  # Joonistab punase hulknurga

tahvel.pack()
raam.mainloop()