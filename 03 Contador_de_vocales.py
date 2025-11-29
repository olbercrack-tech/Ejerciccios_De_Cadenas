 #Dado un poema corto, cuenta cuántas vocales hay y distingue entre vocales normales y vocales con tilde.

poema = "Aún canta el ave y el viento sopla suave"

poema=poema.lower()
print(poema)

Vocales_sin_tilde={
    'a':0,
    'e':0,
    'i':0,
    'o':0,
    'u':0,
}

Vocales_con_tilde= 0

for letra in poema:
    if letra in "aeiou":
        Vocales_sin_tilde[letra] +=1
    elif letra in "áéíóú":
        Vocales_con_tilde +=1

Total_vocales=sum(Vocales_sin_tilde.values()) + Vocales_con_tilde

print("===== diagnostico =====")

print(f"Texto: {poema}")
print(f"Vocales sin tilde: ")
for vocal,cantidad in Vocales_sin_tilde.items():
    print(f"{vocal}:{cantidad}")

print(F"Vocales con tilde:{Vocales_con_tilde}")
print(f"Total de vocales:{Total_vocales}")