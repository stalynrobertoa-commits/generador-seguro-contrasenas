import string

# --- Validación de la longitud ---
while True:
    longitud = int(input("Longitud de la contraseña (8 a 32): "))

    if longitud >= 8 and longitud <= 32:
        print("Longitud válida")
        break
    else:
        print("Longitud inválida, debe estar entre 8 y 32")

# --- Selección de tipos de caracteres ---
while True:
    usar_mayus = input("¿Incluir mayúsculas? (s/n): ").lower() == "s"
    usar_minus = input("¿Incluir minúsculas? (s/n): ").lower() == "s"
    usar_numeros = input("¿Incluir números? (s/n): ").lower() == "s"
    usar_simbolos = input("¿Incluir símbolos? (s/n): ").lower() == "s"

    if not (usar_mayus or usar_minus or usar_numeros or usar_simbolos):
        print("Alerta: debes elegir al menos un tipo de carácter")
    else:
        break

# --- Construcción del conjunto de caracteres ---
conjunto = ""
if usar_mayus:
    conjunto += string.ascii_uppercase
if usar_minus:
    conjunto += string.ascii_lowercase
if usar_numeros:
    conjunto += string.digits
if usar_simbolos:
    conjunto += string.punctuation

print("CONJUNTO:", conjunto)
