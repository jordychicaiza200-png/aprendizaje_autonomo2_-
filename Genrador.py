import secrets
import string

def generar_contrasena(longitud, mayus, minus, numeros, simbolos):
    caracteres = ""
    obligatorios = []
    
    if mayus:
        caracteres += string.ascii_uppercase
        obligatorios.append(secrets.choice(string.ascii_uppercase))
    if minus:
        caracteres += string.ascii_lowercase
        obligatorios.append(secrets.choice(string.ascii_lowercase))
    if numeros:
        caracteres += string.digits
        obligatorios.append(secrets.choice(string.digits))
    if simbolos:
        caracteres += "!@#$%&*?"
        obligatorios.append(secrets.choice("!@#$%&*?"))
    
    while len(obligatorios) < longitud:
        obligatorios.append(secrets.choice(caracteres))
    
    secrets.SystemRandom().shuffle(obligatorios)
    return "".join(obligatorios)

def mostrar_bienvenida():
    print("\n================================")
    print(" BIENVENIDO AL GENERADOR DE CONTRASEÑAS")
    print("================================")


def menu():
    mostrar_bienvenida()

    while True:
        print("\n=== GENERADOR DE CONTRASEÑAS ===")
        try:
            longitud = int(input("Ingrese la longitud (8-64): "))
            if longitud < 8 or longitud > 64:
                print("Error: longitud fuera del rango.")
                continue

            mayus = input("¿Incluir mayúsculas? (s/n): ").lower()
            minus = input("¿Incluir minúsculas? (s/n): ").lower()
            numeros = input("¿Incluir números? (s/n): ").lower()
            simbolos = input("¿Incluir símbolos? (s/n): ").lower()

            respuestas = (mayus, minus, numeros, simbolos)

            if all(op == "n" for op in respuestas):
                print("Debe incluir al menos un tipo de carácter.")
                continue
            opciones ={
                "mayusculas": mayus == "s",
                "minusculas": minus == "s",
                "numeros": numeros == "s",
                "simbolos": simbolos == "s"
    }
 
            contraseña = generar_contrasena(
                longitud,
                opciones["mayusculas"],
                opciones["minusculas"],
                opciones["numeros"],
                opciones["simbolos"]
    )
            
            print("\nContraseña generada:", contraseña)
            repetir = input("¿Generar otra? (s/n): ").lower()
            if repetir == "n":
                print("Gracias por usar el programa.")
                break
        except ValueError:
            print("Error: ingrese un número válido.")
if __name__=="__main__":
     menu()