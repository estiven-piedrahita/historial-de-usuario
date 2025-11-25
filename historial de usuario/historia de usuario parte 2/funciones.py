import inventario1


inventario = []

def menu():
    print("""
              ¡¡MENU!!
          1. AGREGAR PRODUCTO,
          2. INVENTARIO,
          3. ESTADISTICAS,
          4. SALIR.
          
          """)
    opcion = input(" ingrese una opcion (1-4) : ")
    
    return opcion 
        

def agregar_producto():
    while True:   
        nombre = input(" ingrese el nombre de su producto :")
        
        precio = input( " ingrese el precio de tu producto : ")
        if not precio.strip().isdigit():
            print("\n error,  ingrese un digito numerico, vuelve a intentarlo ")
            continue
        else: 
            precio = round(float(precio))
            
        cantidad = input ( " ingrese las unidades de tu producto : ")
        if not cantidad.strip().isdigit():
            print("\n error, ingrese un dato valido, vuelve a intentarlo.")
            continue
        else:
            cantidad = int(cantidad)
            
        dicio_producto = {"nombre": nombre,
                        "precio": precio,
                        "cantidad": cantidad,
                        }
        inventario.append(dicio_producto)
        print("\n producto ingresado. ")
        break
        
def mostrar_productos():
    if len(inventario) == 0:
        print(" \n ¡¡ todavia no tienes productos agregados !! ")
        return
        
    for x in inventario:
        print(f" producto :{x["nombre"] }, precio : {x["precio"]}, cantidad : {x["cantidad"]}  ")
        
        
def calcular_estadisticas():
    if len(inventario) == 0:
        print(" ¡¡ todavia no tienes productos agregados !! ")
        return
    
    valor_total = 0
    cantidad_total = 0
    
    
    for x in inventario:
        valor_total += x["precio"] * x["cantidad"]
        cantidad_total += x["cantidad"]
    
    print(f" valor total del inventario : {valor_total}$")
    print(f" la cantidad total es : {cantidad_total} unidades. ")
    
def salir(): 
    print("saliendo..")
 
# mostrar = "perro" 
num1 = int(input("Numero1: "))
num2= int(input("Numero2: "))
 
# inventario1.prueba(12345)   
inventario1.suma(9,6)   
# inventario1.prueba(mostrar)  
inventario1.suma(num1,num2)

print(inventario1.suma1())

while True:
    match menu():
        case "1":
            agregar_producto()
        case "2":
            mostrar_productos()
        case "3":
            inventario1.calcular_estadisticas()
        case "4":
            salir()
            break
        
        
            
        
            
            
          
        