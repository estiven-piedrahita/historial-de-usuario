

continuacion = True
inventario = [] # variable global

while continuacion: #con este bucle envuelvo todo el inventario para marjenes de errores
# menu
    print("""
    1. agregar producto,
    2. Mostrar inventario,
    3. calcular estadisticas,
    4. salir
    """)
#valido los errores al ingresar la opcion del menu 
# para dar un aviso por si el usuario ingresa un dato erroneo
    while True:
        try:
            
            opcion = int(input(" selecciona una opcion (1-4) : ")) 
            break
        except ValueError:
            print(" \n ingresa solo digitos numericos \n ")
    if opcion <1 or opcion >4 :
        print("\n !! error !! vuelve a intentarlo")
        continue
#  le pido que agregue el producto,precio y cantidad y valido errores con avisos.
    elif opcion == 1 :
        nombre = input(" ingrese su producto ")
        while True:   
            try:  
                precio = round(float(input("Ingrese porfavor el precio : ")))
                break
            except ValueError:
                print("\n -- Ingresa correctamente el precio --")
        while True:   
            cantidad = input(" Ingresa la cantidad : ")
            if not cantidad.isdigit():
                print(" \n ingresa la cantidad correctamente ")
                continue
            else:
                cantidad = int(cantidad)
                break
        
# creo un diccionario con los datos que le pedi al usuario ingresar
        dicio_productos = {"nombre":nombre,
                   "precio":precio,
                   "cantidad": cantidad } 
# agrego el diccionario a una lista llamada inventario donde se almacenan todos los productos agregados
        inventario.append(dicio_productos)
        print("\n producto agregado.. ")
 # inventario              
    elif opcion == 2 :
        print("\n  INVENTARIO \n")
        if len(inventario) == 0: # valido que si alla productos agregados 
            print(" \n no tienes nada agregado en el inventario. ") # si no hay agregados dejo un mensaje y vuelvo al menu
            continue
# con esto muestro los productos agregados en el inventario.
        for lista in inventario:
            print(f"producto : {lista["nombre"]} / precio : {lista["precio"]}$  / cantidad : {lista["cantidad"]}")
         
    elif opcion == 3 :
        print(" \n ESTADISTICAS \n")
        if len(inventario) == 0: # valido si hay productos agregados 
            print(" \n no tienes nada agregado en el inventario. ")
            continue
 # nombro las variables para mostrar las estadisticas 
        valor_total = 0
        cantidad_total = 0
        
 # recorro el inventario y sumo los precios para un valor final junto a todas las cantidades 
        for lista in inventario:
            valor_total += lista["precio"] * lista["cantidad"]
            cantidad_total += lista["cantidad"]
           
# imprimo el total del inverntario en precios y la cantidad total de unidades  
        print(f" valor total del inventario :{round(valor_total)}$ ")
        print(f" cantidad total : {cantidad_total} ")
    
    # salir del programa
    elif opcion == 4 :
        print(" \n hasta pronto, feliz dia. ")
        continuacion = False
    
    else :
        print(" error, ingresa los datos correctamente")
        continue
        