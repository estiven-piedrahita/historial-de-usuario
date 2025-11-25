import csv
inventario = [] 
archivo = "archivo.csv"

# funcion que me agrega los productos a un diccionariio y luego a una lista llamada inventario
def agregar_producto(inventario):
    print(" // AGREGAR PRODUCTO // ")
    while True: #envuelvo el programa en un bucle while, margenes de errores

        id = len(inventario) + 1 # esto es para generar un id en los productos agregados el cual cada diccionario le agrega 1
        # le pido al usuario que ingrese un producto 
        nombre = input(" ingrese el nombre de su producto :").lower()
        #le pido que ingrese el precio del producto
        precio = input(" ingrese el precio de tu producto : ")
        if not precio.strip().isdigit(): #esto me dice que si precio no es un digito me genere error y me pregunte otra vez
            print("\n error,  ingrese un digito numerico, vuelve a intentarlo ")
            continue
        else: #si es un digito lo agregado esto me convierte precio en un float y me lo redondea para no tener decimales
            precio = round(float(precio))
        #pido cantidad al usuario    
        cantidad = input(" ingrese las unidades de tu producto : ")
        if not cantidad.strip().isdigit():# lo mismo si no es un digito me lo devuelve 
            print("\n error, ingrese un dato valido, vuelve a intentarlo.")
            continue
        else:# si es convertimos cantidad en un int
            cantidad = int(cantidad)
         # creamos un diccionario el cual lo vamos a utilizar para almacenar lo que ingreso el usuario con clave y el valor es la variable   
        dicio_producto = {
            "id": id,
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad,
        }
        # aca cojemos y con una lista que esta global llamada inventario que esta vacia solo agregamos el dicionario a la lista 
        inventario.append(dicio_producto)
        return inventario # se retorna la informacion inventario a la funcion



# esta funcion cumple con mostrar el inventario total 
def mostrar_inventario(inventario):
    if len(inventario) == 0:# se valida si hay algo agregado, si no se genera un mensaje y se retorna al menu
        print(" \n ¡¡ todavia no tienes productos agregados !! ")
        return
    print("// MOSTRAR INVENTARIO COMPLETO // ")    
    for x in inventario:# aca con un bucle for recorremos el inventario buscando cada id,nombre,precio,cantidad como llave para darme el valor
        print(f"ID : {x["id"]} , producto :{x["nombre"] } , precio : {x["precio"]} , cantidad : {x["cantidad"]}  ")
        
 #funcion que me busca un producto dentro de la lista    
def buscar_producto(inventario):
    contador = 0 #variable pa un contador
    max_intentos = 5 # variable para maximos intentos
    while contador < max_intentos:# utilizo las variables anteriores para decir que desde que contador sea menor que maximos intentos ejecute el bucle
        if not inventario:# verifico si el inventario esta vacio 
            print(" \n ¡¡ todavia no tienes productos agregados !! ")
            break
        else:    # si no esta vacio le pido al usuario que ingrese el id correspondiente al producto a encontrar  
            id_buscar = input(" \n ingrese el id para encotrar el producto:  ")
            if not id_buscar.isdigit():# si lo anterior no es un digito valido el contador y dejo mensaje y retorno
                contador+= 1
                print("\n Error. ingrese un número de ID válido.")
                print(f" Intentos restantes {max_intentos - contador}")
                continue 
            
            id_buscar = int(id_buscar)# convierto la variable en un int
            
            for xd in inventario: # recorro inventario y si el id es iguall al id ingresado por el usuario muestro el resto 
                if xd ["id"] == id_buscar :
                    print("\n producto encontrado ")
                    print(f"ID : {xd['id']}")
                    print(f" nombre : {xd['nombre']}")
                    print(f"precio : {xd['precio']}")
                    print(f" cantidad : {xd['cantidad']}")
                    return xd
                else :# se ejecuta el contador y un mensaje por si hay un error
                    contador+= 1
    
                    print("\n  Error. ingrese un número de ID válido.")
                    print(f" Intentos restantes {max_intentos - contador}")
                    
    
# funcion para actualizar productos
def actualizar_producto(inventario):
    print(" // ACTUALIZAR PRODUCTOS // ")
    producto = buscar_producto(inventario)# aca reciclo la funcion buscar producto para saber con el id que quiero encontrar y actualizar
    if producto is None: #si la variable producto es none y no tiene informacion un return
        return
    
    while True:# genero  bucleswhile para validar errores al pedir el nuevo nombre
        nuevo_nombre = input(" Establece el nombre del producto. ")
        producto["nombre"] = nuevo_nombre
        break
    while True:# genero  bucle while para validar errores al pedir el nuevo precio
        nuevo_precio = input("\n Establece el nuevo precio  : ")
        if not nuevo_precio.isdigit():
            print(" \n Error. ingrese el precio correctamente")
            continue
        else:
            producto["precio"] = float(nuevo_precio)
            break
    while True:# genero  bucle while para validar errores al pedir la nueva cantidad 
        nueva_cantidad = input(" \n Establece  la nueva cantidad ")
        if not nueva_cantidad.isdigit():
            print("\n Error. ingrese la cantidad correctamente")
            continue
        else: 
            producto["cantidad"] = int(nueva_cantidad)
        break
    print(" producto actualizado correctamente ")
# funcion para eliminar un producto en el inventario
def eliminar(inventario):
    print(" \n // ELIMINAR PRODUCTO // ")
    
    producto = buscar_producto(inventario) # reciclo la funcion de buscar producto para saber que voy a eliminar 
    
    if producto is None:# si producto es none y no tine informacion me retorna el inventario 
        return inventario
    while True: # este bucle  es para validar errores   
        seguro_eliminar = input(f" \n ¿Seguro que quieres eliminar el producto {producto["nombre"]} (si/no)?:  ").lower()
        if seguro_eliminar not in ["si","no"]: # si la variable seguro_eliminar no es (si/no) me vuelve a preguntar 
            print(" \n ingresa la opcion correctamente")
            continue
        # si seguro_eliminar es valido lo siguiente es eliminar el producto buscadoo y se remueve
        elif seguro_eliminar == "si":
            inventario.remove(producto)
            print("\n Producto eliminado correctamente ")
            break
        else: # si la respuesta es no se cancela el proceso
            print("\n Eliminacion cancelada ")
            break
    return inventario # se retorna la informacion al inventario
 # funcion para mostrarnos las estadisticas  derl inventario      
def estadisticas(inventario):
    if not inventario: # valido si hay algo en el inventario
        print(" ¡¡ todavia no tienes nada agregado en el inventario !!")
        return
    
    while True:
        # variables donde voy a almacenar informacion 
        total_precio = 0
        total_cantidad = 0
        producto_mas_caro = None
        producto_mayor_stock = None
        # mini menu para escoger las estadisticas
        print("""\n
            1. estadisticas de todo el inventario
            2. volver al menu
            """)
        opcion_estadistica = input ( "\n ingresa (1-2): ")# pido que ingrese un digito
        if opcion_estadistica not in ["1","2"]: # valido que ingrese la opcion correcta
            print(" Error. vuelve a inventarlo ")
            continue
        
        if opcion_estadistica == "1":             
            for lista in inventario:# recorro el inventario con una variable lista
                total_precio += lista["precio"] * lista["cantidad"] # voy sumando en total precio, el precio * cantidad de cada producto 
                total_cantidad += lista["cantidad"]# recorro las cantidades y se van sumando
                # aca producto_mas_caro comienza en none  despues recorre los precio y si es mayor que el producto_mas_caro se va guardando y asi por todo el inventario
                if producto_mas_caro is None or lista["precio"] > producto_mas_caro["precio"]:
                    producto_mas_caro = lista # aca se guarda el producto mas caro 
                if producto_mayor_stock is None or lista["cantidad"] > producto_mayor_stock["cantidad"]:
                    producto_mayor_stock = lista
               # see imprime toda la informacion que nos va a dar en consola     
            print("\n // ESTADISTICAS DEL INVENTARIO // ")
            print(f" el precio total del inventario es : {total_precio}$")         
            print(f" la cantidad total del inventario es : {total_cantidad}")
            print(f" El producto más caro es: {producto_mas_caro['nombre']} ({producto_mas_caro['precio']}$)")
            print(f" El producto con mayor stock es: {producto_mayor_stock['nombre']} ({producto_mayor_stock['cantidad']} unidades)")
            break

            
            # aca es la opcion de salir si escoje la opcion 2 me saca del bucle
        elif opcion_estadistica == "2":
            print(" ¡¡SALIENDO...!!")
            break
 # la funcion de guardar  nos guarda lo que tengamos en memoria al archivo csv       
def guardar_csv(inventario):
    # abrimos el archivo y ponemos el nombre del archivo junto al metodo ya sea escribir o leer
    with open( archivo, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id","nombre","precio","cantidad"]) #nombramos el encabezado en el archivo
        for producto in inventario: # recorremos una lista  en inventario para agregarlos en el archivo 
            writer.writerow([producto["id"], producto["nombre"], producto["precio"], producto["cantidad"]])
            
        print(" ¡¡AÑADIDO CON EXITO!!")
    # esta funcion sube la informacion guardada en el archivo cuando el programa inicia y l sube a memoria    
def cargar_csv(inventario):
        with open(archivo, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            # esto me salta el encabezado para que no lo tome como una linea
            next(reader)  

            inventario.clear()  # limpia el inventario para quee no allan duplicados

            for fila in reader:
                id, nombre, precio, cantidad = fila

                inventario.append({
                    "id": int(id),
                    "nombre": nombre,
                    "precio": float(precio),
                    "cantidad": int(cantidad)
                })

        print(" ¡¡ARCHIVO CARGADO CON ÉXITO!!")
        
        
        
    
def salir():
    exit()
          
        
    

    




        
    
        
                
                
            
            
            
        