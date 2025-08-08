def quick_sort(lista):
    if len(lista) <=1:
        return lista
    pivote = lista[0]
    primero = [x for x in lista[1:] if x < pivote]
    igual = [x for x in lista if x == pivote]
    ultimo = [x for x in lista[1:] if x > pivote]
    return quick_sort(primero) + igual + quick_sort(ultimo)

def mostrar(diccionario):
    for numero_dorsal, datos in diccionario:
        print(f"Número de dorsal: {numero_dorsal}")
        print(f"Nombre: {datos["nombre"]}")
        print(f"Edad: {datos["edad"]}")
        print(f"Categoria: {datos["categoria"]}")

participantes={}
opcion = 0
while opcion!=4:
    try:

        print("[1] Registrar participantes")
        print("[2] Mostrar participantes ordenados por nombre")
        print("[3] Mostrar participantes ordenados por edad")
        print("[4] Salir")
        opcion = int(input("Elija una opcion: "))
        if opcion in [1,2,3,4]:
            match opcion:
                case 1:
                    cantidad=int(input("Ingrese la cantidad de participantes que registrará: "))
                    for i in range(cantidad):
                        numero_dorsal=int(input("Ingrese el numero de dorsal: "))
                        nombre=input("Ingrese el nombre: ")
                        edad=int(input("Ingrese el edad: "))
                        catoria=input("Ingrese la catoria: ")
                        participantes[numero_dorsal]={
                            "nombre":nombre,
                            "edad":edad,
                            "catoria":catoria
                        }
                case 2:
                    print("Participantes ordenados por nombre")
                    orden = quick_sort(list(participantes.items()))
                    mostrar(orden)
                case 3:
                    print("Participantes ordenados por edad")
                    orden = quick_sort(list(participantes.items()))
                    mostrar(orden)
                case 4:
                    print("Saliendo del menú...")
        else:
            print("Opcion invalida")
    except ValueError:
        print("Opcion invalida")
    if opcion!=4:
        print("Presione ENTER para continuar")
