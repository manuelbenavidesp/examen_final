juegos = {
    "G001": ["Eclipse Runner", "PC", "accion", "T", True, "NovaStudio"],
    "G002": ["Puzzle Atlas", "Switch", "puzzle", "E", False, "BrightWorks"],
    "G003": ["Sky Legends", "PS5", "aventura", "T", True, "OrionGames"],
    "G004": ["Racing Pulse", "PC", "carreras", "E", True, "VelocityLab"],
    "G005": ["Mystic Farm", "Switch", "simulacion", "E", False, "GreenSeed"],
    "G006": ["Shadow Tactics", "Xbox", "estrategia", "M", False, "IronGate"]
}

inventario = {
    "G001": [9990, 7],
    "G002": [19990, 0],
    "G003": [42990, 3],
    "G004": [14990, 5],
    "G005": [17990, 9],
    "G006": [39990, 2]
}


def obtener_codigo_real(codigo):
    codigo = codigo.strip().upper()
    for cod in juegos:
        if cod.upper() == codigo:
            return cod
    return None


def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    if obtener_codigo_real(codigo) is not None:
        return False
    return True


def validar_titulo(titulo):
    return titulo.strip() != ""


def validar_plataforma(plataforma):
    return plataforma.strip() != ""


def validar_genero(genero):
    return genero.strip() != ""


def validar_clasificacion(clasificacion):
    return clasificacion in ["E", "T", "M"]


def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ["s", "n"]


def validar_editor(editor):
    return editor.strip() != ""


def validar_precio(precio):
    return precio > 0


def validar_stock(stock):
    return stock >= 0


def stock_plataforma(plataforma):
    total_stock = 0

    for codigo, datos_juego in juegos.items():
        if datos_juego[1].lower() == plataforma.lower():
            total_stock += inventario[codigo][1]

    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max):
    lista_juegos = []

    for codigo, datos_inventario in inventario.items():
        precio = datos_inventario[0]
        stock = datos_inventario[1]

        if precio >= p_min and precio <= p_max and stock != 0:
            titulo = juegos[codigo][0]
            lista_juegos.append(f"{titulo}--{codigo}")

    lista_juegos.sort()

    if len(lista_juegos) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        print(f"Los juegos encontrados son: {lista_juegos}")


def actualizar_precio(codigo, nuevo_precio):
    codigo_real = obtener_codigo_real(codigo)

    if codigo_real is None:
        return False

    inventario[codigo_real][0] = nuevo_precio
    return True


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    codigo = codigo.strip().upper()

    if codigo in juegos or codigo in inventario:
        return False

    juegos[codigo] = [titulo.strip(), plataforma.strip(), genero.strip(), clasificacion, multiplayer, editor.strip()]
    inventario[codigo] = [precio, stock]
    return True


def eliminar_juego(codigo):
    codigo_real = obtener_codigo_real(codigo)

    if codigo_real is None:
        return False

    del juegos[codigo_real]
    del inventario[codigo_real]
    return True


while True:
    print("========== MENU PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Busqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

    opcion = input("Ingrese opcion: ")

    if opcion == "1":
        plataforma = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plataforma)

    elif opcion == "2":
        while True:
            try:
                p_min = int(input("Ingrese precio minimo: "))
                p_max = int(input("Ingrese precio maximo: "))

                if p_min < 0 or p_max < 0 or p_min > p_max:
                    print("Debe ingresar valores enteros")
                else:
                    busqueda_precio(p_min, p_max)
                    break
            except ValueError:
                print("Debe ingresar valores enteros")

    elif opcion == "3":
        while True:
            codigo = input("Ingrese codigo del juego: ")

            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        break
                except ValueError:
                    pass

            if actualizar_precio(codigo, nuevo_precio):
                print("Precio actualizado")
            else:
                print("El codigo no existe")

            while True:
                respuesta = input("Desea actualizar otro precio (s/n)?: ").lower()
                if respuesta == "s" or respuesta == "n":
                    break

            if respuesta == "n":
                break

    elif opcion == "4":
        codigo = input("Ingrese codigo del juego: ")
        titulo = input("Ingrese titulo: ")
        plataforma = input("Ingrese plataforma: ")
        genero = input("Ingrese genero: ")
        clasificacion = input("Ingrese clasificacion: ").upper()
        multiplayer_ingreso = input("Es multiplayer? (s/n): ").lower()
        editor = input("Ingrese editor: ")

        try:
            precio = int(input("Ingrese precio: "))
            stock = int(input("Ingrese stock: "))
        except ValueError:
            print("Debe ingresar valores enteros")
            continue

        if not validar_codigo(codigo):
            if codigo.strip() == "":
                print("Codigo invalido")
            else:
                print("El codigo ya existe")
        elif not validar_titulo(titulo):
            print("Titulo invalido")
        elif not validar_plataforma(plataforma):
            print("Plataforma invalida")
        elif not validar_genero(genero):
            print("Genero invalido")
        elif not validar_clasificacion(clasificacion):
            print("Clasificacion invalida")
        elif not validar_multiplayer(multiplayer_ingreso):
            print("Multiplayer invalido")
        elif not validar_editor(editor):
            print("Editor invalido")
        elif not validar_precio(precio):
            print("Precio invalido")
        elif not validar_stock(stock):
            print("Stock invalido")
        else:
            if multiplayer_ingreso == "s":
                multiplayer = True
            else:
                multiplayer = False

            if agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
                print("Juego agregado")
            else:
                print("El codigo ya existe")

    elif opcion == "5":
        codigo = input("Ingrese codigo del juego: ")

        if eliminar_juego(codigo):
            print("Juego eliminado")
        else:
            print("El codigo no existe")

    elif opcion == "6":
        print("Programa finalizado.")
        break

    else:
        print("Debe seleccionar una opcion valida")