Generador de Contraseñas Seguras en Python

Integrante: Stalyn Aldás
Fecha: 13 de diciembre de 2026

Objetivo del sistema:
Desarrollar una aplicación modular de en Python capaz de generar contraseñas aleatorias y seguras personalizadas según los criterios del usuario, evaluar su nivel de fortaleza y facilitar su copia directa al portapapeles del sistema operativo.

Descripción de funcionalidades:
El sistema le pide al usuario la longitud deseada de la contraseña y valida que el número sea entero y que esté entre el rango de 8 y 32 caracteres antes de continuar. Posteriormente, permite personalizar la contraseña con mayúsculas, minúsculas, números y símbolos mediante S y N para incluir letras y los símbolos seleccionados, solo los cinco que elegí, exigiendo que se seleccione al menos un tipo de carácter. Luego de que se validen las opciones, construye el conjunto de caracteres disponibles y genera una contraseña totalmente aleatoria de forma segura usando el módulo secrets. Luego simplemente evaluará el nivel de fortaleza de la clave entre rangos débil, mediana y fuerte, en donde se calificará según su longitud y el tipo de caracteres elegidos por el usuario. Y por último, ya solo da la opción de copiar automáticamente al portapapeles de Windows o no. Y todo esto está hecho de forma modular, donde la lógica de validación, generación, evaluación y copia está en funciones.py y el flujo principal de ejecución en generador.py.
