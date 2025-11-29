"""ecibes el nombre completo y el número de documento de 
una persona con mayúsculas/minúsculas desordenadas y espacios extra. Debes limpiar la entrada y generar un identificador estandarizado."""

Nombre_raw=" aNa carLos  bravo  "
documento_raw = "  ab-1534-cd  "


print("--------Nombre original-------")
print(Nombre_raw)
print("")

print("--------Documento original-------")
print(documento_raw)
print("")

print("------Documento Ordenada------")
Nombre_Limpio= Nombre_raw.strip()
Documento_Limpio= documento_raw.strip()

Palabras=Nombre_Limpio.split()

nombre_capitalizado = ' '.join([palabra.capitalize() for palabra in Palabras])

Documneto_sin_guiones= Documento_Limpio.replace('-', '')
Documento_en_Mayuscula=Documneto_sin_guiones.upper()

Id_generado=(f"{nombre_capitalizado.upper()} - Doc: {Documento_en_Mayuscula}")

print(Id_generado)