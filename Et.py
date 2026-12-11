herramientas = {
    'H001': ["Taladro Percutor", "electrica", "taladro", "Bosch", "alemania", True],
    "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
    "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
    "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
    "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
    "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True]
}

bodega = {
    "H001": [89990, 8],
    "H002": [12990, 15],
    "H003": [149990, 3],
    "H004": [199990, 0],
    "H005": [34990, 6],
    "H006": [79990, 4]
}

def Mostrar_menu():
    print("="*10, "MENÚ PRINCIPAL", "="*10)
    print("1. Unidades por categoria")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")

def leer_opc():
    try:
        opc=int(input("ingrese la opcion que desea: "))
        if opc >=1 or opc <=6:
            pass

    except ValueError:
        print("debe de ingresar un valor entero")

def unidades_categoria(herramientas,bodega,categoria):
    categoria=input("Ingrese la categoria que busca: ").lower
    if categoria in herramientas and bodega:
        print(herramientas)



def busqueda_precio(herramientas,bodega,p_min,p_max):
    p_min = int(input("Ingrese el precio minimo: "))
    p_max = int(input("ingrese el precio maximo: "))
    try:

        if p_min <=0 or p_min > p_max:
            print("El precio minimo debe ser mayor o igul a 0 y menor o igual al precio maximo.")
            return
    except ValueError:
        print("debe de ingresar un valor entero")

    for p_min,p_max in range [herramientas,bodega]:
        print(herramientas,bodega)


def buscar_codigo(bodega,codigo):
    codigo=input("ingrese el codigo a buscar: ")
    if codigo in bodega:
        return True
    else:
        return False
    
def actualizar_precio(bodega,codigo,nuevo_precio):
    buscar_codigo()
    if codigo == True:
        print("precio actualizado")
        return True
    
