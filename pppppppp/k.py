#funcion para el menu
def menu():
    print('''========== MENÚ PRINCIPAL ==========
1. Total de reproducciones por plataforma
2. Búsqueda de series por rango de vistas
3. Actualizar precio de arriendo
4. Agregar nueva serie
5. Eliminar serie
6. Salir
=====================================''')
    try: 
        opcion=int(input("Ingrese opcion:"))
        return opcion
    except ValueError: 
        print("Deve ser un nuero entero.")
        return
    
#finciones para las opciones
def total_reproducciones(plataforma, dicionario_peliculas, dicionario_metricas):
    acumulador=0
    for clave_peliculas, valor_pelicula in dicionario_peliculas.items():
        if valor_pelicula[1]==plataforma:
            for clave_metricas, valor_metricas in dicionario_metricas.items():
                if clave_metricas==clave_peliculas:
                    acumulador+=valor_metricas[1] 
                    break
                    
    print(f"hay {acumulador} reproduciones en {plataforma}")

def buscar_por_vistas(min_vistas, max_vistas, dicionario_metricas, dicionario_peliculas ):
    lista_claves=[]
    for clave_metrica, valor_metrica in dicionario_metricas.items():
        if valor_metrica[1]>min_vistas and valor_metrica[1]<max_vistas:
            for clave_pelicula, valor_pelicula in dicionario_peliculas.items():
                if clave_pelicula==clave_metrica:
                    lista_claves.append(f"{clave_pelicula}--{valor_pelicula[0]}")
    
    if len(lista_claves)==0:
        print("No hay series en ese rango de reproducciones.")
    else:
        lista_claves.sort()
        for i in lista_claves:
            print(i)
            
def actualizar_precio(codigo, nuevo_precio, dicionario_metricas):
    for clave, valor in dicionario_metricas.items():
        if codigo==clave:
            valor[0]=nuevo_precio 
            return True
    return False

def agregar_serie(codigo, titulo, plataforma, genero, clasificacion, original, precio, reproducciones, dicionario_metricas, dicionario_peliculas):
    dicionario_metricas[codigo]=[precio, reproducciones]
    dicionario_peliculas[codigo]=[titulo, plataforma, genero, clasificacion, original]
    return True
    
def eliminar_serie(codigo, dicionario_metricas, dicionario_peliculas):
    if codigo in dicionario_metricas.keys() and codigo in dicionario_peliculas.keys():
        del dicionario_metricas[codigo]
        del dicionario_peliculas[codigo]
        return True
    else: 
        return False
#funciones para validdar
def validar_codigo(codigo, dicionario_metricas, dicionario_pelicula):
    if len(codigo)==0:
        return False
    elif codigo in dicionario_metricas.keys() and codigo in dicionario_pelicula.keys():
        return False
    elif not codigo.strip():
        return False
    else:
        return True

def validar_etiquetas(texto): #esta funcion sirve para que retorne False si esta vacio o es solo espacios vacios
    if len(texto)==0:
        return False
    elif not texto.strip():
        return False
    else: return True
    
def validar_clasificscion(clasificacion):
    if validar_etiquetas(clasificacion)==False:
        return False
    elif "TEEN" != clasificacion and "18+" != clasificacion:
        return False
    else: return True
    
def validar_original(original): 
    if original == "s":
        return True
    elif original == "n":
        return False
    
def validar_variables_numeros(numero): #esta funcion sirve para validar el precio y las reproducuines
    if numero >=0:
        return True
    else:
        return False

    
    
#programa principal
peliculas = {
'S001': ['Stranger Things', 'netflix', 'Ciencia Ficcion', 'TEEN', True],
'S002': ['The Mandalorian', 'disney+', 'Sci-Fi', 'TEEN', False],
'S003': ['The Boys', 'prime video', 'Accion', '18+', False]
}

metricas = {
'S001': [0, 450],
'S002': [2500, 120],
'S003': [0, 890]
}

while True:
    match (opcion:=menu()):
        case 1: 
            plataforma=input("Ingrese la plataforma: ").strip().lower()
            total_reproducciones(plataforma, peliculas, metricas)
            
        case 2: 
            while True:
                try:
                    vista_minima = int(input("Ingrese la cantidad mínima de vistas: "))
                    vista_maxima = int(input("Ingrese la cantidad máxima de vistas: "))

                    if vista_minima > vista_maxima:
                        raise Exception("Error: la cantidad mínima no debe superar a la cantidad máxima.")

                except ValueError:
                    print("Debe ingresar valores enteros.")
                    break
                except Exception as e:
                    print(e)
                    break
                
                buscar_por_vistas(vista_minima, vista_maxima, metricas, peliculas)
                break
                    
        case 3: 
            while True:
                codigo=input("ingrese el codigo: ").upper().strip()
                try:
                 precio=int(input("ingrese el precio: "))
                except ValueError: 
                    print("Debes er un numero entero")
                    break
                if actualizar_precio(codigo, precio, metricas):
                    print("Precio actualizado.")
                    
                    desicion=input("¿deseas cambiar otro precio (s/n): ").strip().lower()
                    while True:
                        if desicion != "n" and desicion != "s":
                            desicion=input("opcion invalida, intentalo de nuevo (s/n): ").strip().lower()
                        else: 
                            break
                    
                    if desicion == "s":
                        pass
                    elif desicion == "n":
                        break
                    
                else:
                    print("El código no existe.")
                    desicion=input("¿deseas cambiar otro precio (s/n): ").strip().lower()
                    while True:
                        if desicion != "n" and desicion != "s":
                            desicion=input("opcion invalida, intentalo de nuevo (s/n): ").strip().lower()
                        else: 
                            break
                    
                    if desicion == "s":
                        pass
                    elif desicion == "n":
                        break
                
        case 4: 
            while True:
                codigo=input("ingrese el codigo: ").upper().strip()
                if validar_codigo(codigo, metricas, peliculas):
                    pass
                else: 
                    print("el codigo ya existe o no es valido.")
                    break
                titulo=input("ingrese el titulo de pa pelicula: ").lower().strip()
                if validar_etiquetas(titulo):
                    pass
                else: 
                    print("Titulo no valido.")
                    break
                plataforma=input("ingrese la plataforma: ").lower().strip()
                if validar_etiquetas(plataforma):
                    pass
                else:
                    print("nombre de la plataforma invalida.")
                    break
                genero=input("ingrese el genero: ").lower().strip()
                if validar_etiquetas(genero):
                    pass
                else:
                    print("genero invalido.")
                    break
                clasificacion=input("ingrese la clasificacion (TEEN/18+): ").upper().strip()
                if validar_clasificscion(clasificacion):
                   pass
                else: 
                    print("clasificacion invalida. ")
                    break
                original=input("¿es original? (s/n): ").lower().strip()
                original = validar_original(original)
                if original == None:
                    print("respuesta invalida.")
                    break
                else: pass
                try: 
                    precio=int(input("ingrese el precio: "))
                    if validar_variables_numeros(precio):
                        pass
                    else:
                        print("precio invalido.")
                        break
                    reproducciones=int(input("ingrese la cantidad de reproducuiones."))
                    if validar_variables_numeros(reproducciones):
                        pass
                    else:
                        print("registro de reproduciones invalida.")
                        break
                except ValueError: 
                    print("tiene que ser un numero entero.")
                    break
                
                if agregar_serie(codigo, titulo, plataforma, genero, clasificacion, original, precio, reproducciones, metricas, peliculas):
                    print("serie agregada.")
                    break 
        case 5: 
            codigo=input("ingrese el codigo: ").upper().strip()
            if eliminar_serie(codigo, metricas, peliculas):
                print("Serie eliminada")
            else:
                print("codigo no existe.")
        case 6: 
            print("Programa finalizado.")
            break
        case _:
            print("Debe seleccionar una opción válida")