# Escribe un programa que recorra un texto y reporte las posiciones en las que aparece una palabra clave.
texto = input("Ingresa el texto: ")
clave = input("Ingresa la palabra a buscar: ")

posiciones = []
inicio = 0


while inicio < len(texto):
    posicion = texto.find(clave, inicio)
    
    if posicion == -1:  
        break
    
    posiciones.append(posicion)
    inicio = posicion + 1 

 
print(f"\n---- RESULTADOS -----")
print(f"Texto: {texto}")
print(f"Palabra buscada: {clave}")
print(f"Coincidencias encontradas: {len(posiciones)}")
print(f"Posiciones: {posiciones}")