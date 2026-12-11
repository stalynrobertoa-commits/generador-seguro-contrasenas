from funciones import calcular_fortaleza
from funciones import copiar_portapapeles
from funciones import formar_conjunto
from funciones import generar_contraseña
from funciones import pedir_datos
from funciones import preguntar_si_no


def main():
    longitud, opciones = pedir_datos()
    conjunto = formar_conjunto(opciones)
    contraseña = generar_contraseña(conjunto, longitud)
    fortaleza = calcular_fortaleza(opciones, longitud)

    print("Contraseña generada:", contraseña)
    print("Fortaleza:", fortaleza)

    if preguntar_si_no("¿Desea copiarla al portapapeles?"):
        copiar_portapapeles(contraseña)
        print("Contraseña copiada al portapapeles")


main()