def validar_texto(texto):
    if texto.strip() == "":
        return False
    return True

def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_unidades(unidades):
    if unidades >= 0:
        return True
    return False

def validar_unisex(opcion):
    if opcion.lower() == "s" or opcion.lower() == "n":
        return True
    return False

def mostrar_menu():
    print("=======MENU PRINCIPAL=======")
    print("1. unidades por categoria")
    print("2. busqueda de prendas")
    print("3. actualizar precio de prendas")
    print("4. agregar prenda")
    print("5. eliminar prenda")
    print("6. salir")
    print("=============================")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingrese opción: "))
            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
            opcion = 0
    return opcion

def buscar_codigo(codigo, prendas):
    for cod in prendas.keys():
        if cod.upper() == codigo.upper():
            return True
    return False

def unidades_categoria(categoria, prendas, bodega):
    total_unidades = 0
    for cod, datos in prendas.items():
        if datos[1].lower() == categoria.lower():
            if cod in bodega:
                total_unidades = total_unidades + bodega[cod][1]
    print("El total de unidades disponibles es:", total_unidades)

def busqueda_precio(p_min, p_max, prendas, bodega):
    resultados = []
    for cod, datos_b in bodega.items():
        precio = datos_b[0]
        unidades = datos_b[1]
        if p_min <= precio <= p_max and unidades > 0:
            if cod in prendas:
                nombre = prendas[cod][0]
                resultados.append(nombre + "--" + cod)
    resultados.sort()

    if len(resultados) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print("Las prendas encontradas son:", resultados)

def actualizar_precio(codigo, nuevo_precio, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        for cod in bodega.keys():
            if cod.upper() == codigo.upper():
                bodega[cod][0] = nuevo_precio
                return True
    return False

def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        return False
    prendas[codigo] = [nombre, categoria, talla, color, material, es_unisex]
    bodega[codigo] = [precio, unidades]
    return True

def eliminar_prenda(codigo, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        clave_exacta = ""
        for cod in prendas.keys():
            if cod.upper() == codigo.upper():
                clave_exacta = cod
                break
        if clave_exacta != "":
            prendas.pop(clave_exacta)
            bodega.pop(clave_exacta)
            return True
    return False


# INICIO
prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
}

bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 5],
    'S006': [14990, 2]
}

opcion = 0 

# PROCESO
while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()
    
    if opcion == 1:
        categoria_buscada = input("Ingrese categoría a consultar: ").strip()
        unidades_categoria(categoria_buscada, prendas, bodega)

    elif opcion == 2:
        try:
            p_min = int(input("Ingrese precio mínimo: "))
            p_max = int(input("Ingrese precio máximo: "))
            if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                busqueda_precio(p_min, p_max, prendas, bodega)
            else:
                print("Error: Los precios deben ser mayores o iguales a cero, y el mínimo menor o igual al máximo.")
        except ValueError:
            print("Debe ingresar valores enteros")

    elif opcion == 3:
        repetir = "s"
        while repetir.lower() == "s":
            codigo_precio = input("Ingrese código de la prenda: ").strip()
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if validar_precio(nuevo_precio) == True:
                    exito = actualizar_precio(codigo_precio, nuevo_precio, prendas, bodega)
                    if exito == True:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("Error: El precio debe ser un número entero mayor que cero.")
            except ValueError:
                print("Debe ingresar valores enteros")
            repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip()

    elif opcion == 4:
        codigo = input("Ingrese código de la prenda: ").strip()
        if validar_texto(codigo) == False:
            print("Error: El código no puede estar vacío.")
            continue
            
        nombre = input("Ingrese nombre: ").strip()
        if validar_texto(nombre) == False:
            print("Error: El nombre no puede estar vacío.")
            continue
            
        categoria = input("Ingrese categoría: ").strip()
        if validar_texto(categoria) == False:
            print("Error: La categoría no puede estar vacía.")
            continue

        talla = input("Ingrese talla: ").strip()
        if validar_texto(talla) == False:
            print("Error: La talla no puede estar vacía.")
            continue
            
        color = input("Ingrese color: ").strip()
        if validar_texto(color) == False:
            print("Error: El color no puede estar vacío.")
            continue
            
        material = input("Ingrese material: ").strip()
        if validar_texto(material) == False:
            print("Error: El material no puede estar vacío.")
            continue
            
        unisex_str = input("¿Es unisex? (s/n): ").strip()
        if validar_unisex(unisex_str) == False:
            print("Error: Debe ingresar 's' o 'n'.")
            continue
        es_unisex = True if unisex_str.lower() == "s" else False
        
        try:
            precio = int(input("Ingrese precio: "))
            if validar_precio(precio) == False:
                print("Error: El precio debe ser un entero mayor que cero.")
                continue
        except ValueError:
            print("Debe ingresar valores enteros")
            continue

        try:
            unidades = int(input("Ingrese unidades: "))
            if validar_unidades(unidades) == False:
                print("Error: Las unidades deben ser un entero mayor o igual a cero.")
                continue
        except ValueError:
            print("Debe ingresar valores enteros")
            continue
            
        agregado = agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega)
        if agregado == True:
            print("Prenda agregada")
        else:
            print("El código ya existe")

    elif opcion == 5:
        codigo_eliminar = input("Ingrese código de la prenda: ").strip()
        eliminado = eliminar_prenda(codigo_eliminar, prendas, bodega)
        if eliminado == True:
            print("Prenda eliminada")
        else:
            print("El código no existe")
            
    elif opcion == 6:
        # SALIDA
        print("Programa finalizado.")

    




