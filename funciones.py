import secrets
import string
import subprocess

SIMBOLOS = ["!", "@", "#", "$", "%"]


def longitud_valida(longitud):
    """Verifica que la longitud esté entre 8 y 32 caracteres."""
    if longitud >= 8 and longitud <= 32:
        return True
    return False


def preguntar_si_no(mensaje):
    """Solicita una respuesta afirmativa o negativa por consola."""
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta == "s" or respuesta == "si" or respuesta == "sí":
            return True
        if respuesta == "n" or respuesta == "no":
            return False
        print("Entrada no válida. Responde con 's' o 'n'.")


def pedir_datos():
    """Solicita y valida la longitud y los tipos de caracteres."""
    while True:
        texto_longitud = input("Ingrese la longitud de la contraseña (8 a 32): ").strip()

        if not texto_longitud.isdigit():
            print("Error: debe ser un número entero.")
            continue

        longitud = int(texto_longitud)

        if not longitud_valida(longitud):
            print("Error: la longitud debe estar entre 8 y 32.")
            continue

        opciones = {
            "mayusculas": preguntar_si_no("¿Incluir letras mayúsculas?"),
            "minusculas": preguntar_si_no("¿Incluir letras minúsculas?"),
            "digitos": preguntar_si_no("¿Incluir números?"),
            "simbolos": preguntar_si_no("¿Incluir símbolos (!@#$%)?"),
        }

        if not (True in opciones.values()):
            print("Error: elija al menos un tipo de carácter.")
            continue

        return longitud, opciones


def formar_conjunto(opciones):
    """Construye la lista de caracteres disponibles según las opciones elegidas."""
    conjunto = []

    if opciones["mayusculas"]:
        for letra in string.ascii_uppercase:
            conjunto.append(letra)

    if opciones["minusculas"]:
        for letra in string.ascii_lowercase:
            conjunto.append(letra)

    if opciones["digitos"]:
        for numero in string.digits:
            conjunto.append(numero)

    if opciones["simbolos"]:
        for simbolo in SIMBOLOS:
            conjunto.append(simbolo)

    return conjunto


def generar_contraseña(conjunto, longitud):
    """Genera una contraseña aleatoria de forma segura."""
    contraseña = ""
    for _ in range(longitud):
        contraseña = contraseña + secrets.choice(conjunto)

    return contraseña


def calcular_fortaleza(opciones, longitud):
    """Evalúa el nivel de fortaleza según variedad de caracteres y longitud."""
    tipos_activos = 0
    for activo in opciones.values():
        if activo:
            tipos_activos = tipos_activos + 1

    if longitud >= 16 and tipos_activos >= 3:
        return "Fuerte"
    if longitud >= 10 and tipos_activos >= 2:
        return "Media"
    return "Débil"


def copiar_portapapeles(texto):
    """Copia el texto indicado al portapapeles usando subprocess y clip."""
    subprocess.run(["clip"], input=texto.encode("utf-16le"), check=True)