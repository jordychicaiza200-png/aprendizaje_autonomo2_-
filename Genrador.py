import secrets
import string

def generar_contrasena(longitud):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    contrasena = ''.join(secrets.choice(caracteres) for _ in range(longitud))
    return contrasena

print("=== GENERADOR DE CONTRASEÑAS ===")

longitud = int(input("Ingrese la longitud de la contraseña: "))

contrasena = generar_contrasena(longitud)

print("Tu contraseña generada es:", contrasena)