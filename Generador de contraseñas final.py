import string
import secrets
import subprocess

# ---------- ENTRADA Y VALIDACIÓN ----------
while True:
    texto_longitud = input("Longitud de la contraseña (8 a 32): ")
    usar_mayus = input("¿Incluir mayúsculas? (s/n): ").lower() == "s"
    usar_minus = input("¿Incluir minúsculas? (s/n): ").lower() == "s"
    usar_numeros = input("¿Incluir números? (s/n): ").lower() == "s"
    usar_simbolos = input("¿Incluir símbolos? (s/n): ").lower() == "s"

    # Rombo 1: ¿longitud entre 8 y 32?
    # isdigit() revisa que sea un número; si no lo es, ya no se evalúa int()
    # y así el programa no se cae si escriben una letra.
    if not texto_longitud.isdigit() or int(texto_longitud) < 8 or int(texto_longitud) > 32:
        print("Error: la longitud debe ser un número entre 8 y 32")
        continue

    # Rombo 2: ¿se eligió al menos un tipo de carácter?
    if not (usar_mayus or usar_minus or usar_numeros or usar_simbolos):
        print("Alerta: debes elegir al menos un tipo de carácter")
        continue

    break

longitud = int(texto_longitud)

# ---------- FORMAR EL CONJUNTO DE CARACTERES ----------
conjunto = ""
if usar_mayus:
    conjunto += string.ascii_uppercase
if usar_minus:
    conjunto += string.ascii_lowercase
if usar_numeros:
    conjunto += string.digits
if usar_simbolos:
    conjunto += string.punctuation

# ---------- GENERAR LA CONTRASEÑA ----------
# secrets.choice escoge un carácter de forma impredecible (más seguro que random).
# El for repite la elección una vez por cada carácter de la longitud.
contraseña = ""
for i in range(longitud):
    contraseña += secrets.choice(conjunto)

# ---------- MEDIDOR DE FORTALEZA ----------
# Un punto por cada tipo de carácter elegido, más puntos extra por longitud.
puntos = 0
if usar_mayus:
    puntos += 1
if usar_minus:
    puntos += 1
if usar_numeros:
    puntos += 1
if usar_simbolos:
    puntos += 1
if longitud >= 12:
    puntos += 1
if longitud >= 20:
    puntos += 1

if puntos <= 2:
    fortaleza = "Débil"
elif puntos <= 4:
    fortaleza = "Media"
else:
    fortaleza = "Fuerte"

# ---------- MOSTRAR RESULTADOS ----------
print("Contraseña generada:", contraseña)
print("Fortaleza:", fortaleza)

# ---------- COPIAR AL PORTAPAPELES ----------
copiar = input("¿Desea copiarla? (s/n): ").lower()
if copiar == "s":
    subprocess.run(["clip"], input=contraseña, text=True, check=True)
    print("Contraseña copiada al portapapeles")