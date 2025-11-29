#Crea un validador que determine si una contraseña cumple
#  requisitos mínimos: longitud, mayúsculas, minúsculas, dígitos y símbolos.



print("=== VALIDADOR DE CONTRASEÑA ===")
password = input("Ingresa tu contraseña Master: ")


longitud = len(password) >= 8
mayuscula = any(letra.isupper() for letra in password)
minuscula = any(letra.islower() for letra in password)
digito = any(numero.isdigit() for numero in password)
simbolo = any(caracter in "!@#$%^&*" for caracter in password)


print("\n--- RESULTADOS ---")
print(f" Longitud buena: {longitud}")
print(f" Tiene mayúscula: {mayuscula}")
print(f" Tiene minúscula: {minuscula}")
print(f" Tiene número: {digito}")
print(f" Tiene símbolo: {simbolo}")

if longitud and mayuscula and minuscula and digito and simbolo:
    print(" tu contraseña  es valida papu")
else:
    print(" Contraseña no cumple todos los requisitos, Porfa vuelve hacer otra")



