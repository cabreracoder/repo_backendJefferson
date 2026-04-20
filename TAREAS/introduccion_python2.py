#EJERCICIO DONDE PUEDA UTILIZAR LOS CONOCIMIENTOS DE PYTHON BASICOS (LISTAS, DICCIONARIOS, DUPLAS, SETS, CICLOS (FOR Y WHILE)

#CREAR UN PROGRAMA QUE PERMITA A UN USUARIO CREAR UNA AGENDA DE CONTACTOS, DONDE PUEDA AGREGAR,
# ELIMINAR Y MOSTRAR LOS CONTACTOS DE LA AGENDA. CADA CONTACTO DEBE TENER UN NOMBRE, UN NÚMERO DE TELÉFONO Y UN CORREO ELECTRÓNICO.

# Lista donde guardamos los contactos (diccionarios)
agenda = []

# Set para evitar teléfonos repetidos
telefonos = set()

# Agregar contacto
def agregar_contacto():
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    correo = input("Correo: ")

    # Validar teléfono repetido con set
    if telefono in telefonos:
        print("Ese teléfono ya existe")
        return

    contacto = {
        "nombre": nombre,
        "telefono": telefono,
        "correo": correo
    }

    agenda.append(contacto)
    telefonos.add(telefono)

    print("Contacto agregado")


#Mostrar contactos
def mostrar_contactos():
    if not agenda:
        print("Agenda vacía")
        return

    print("\n Lista de contactos:")
    for i, c in enumerate(agenda):
        print(f"{i+1}. {c['nombre']} - {c['telefono']} - {c['correo']}")


#Eliminar contacto
def eliminar_contacto():
    nombre = input("Ingrese el nombre a eliminar: ")

    for c in agenda:
        if c["nombre"] == nombre:
            agenda.remove(c)
            telefonos.remove(c["telefono"])
            print("Contacto eliminado")
            return

    print("Contacto no encontrado")


#Menú principal
while True:
    print("\n--- AGENDA ---")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Eliminar contacto")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        agregar_contacto()
    elif opcion == "2":
        mostrar_contactos()
    elif opcion == "3":
        eliminar_contacto()
    elif opcion == "4":
        break
    else:
        print("Opción no existente")