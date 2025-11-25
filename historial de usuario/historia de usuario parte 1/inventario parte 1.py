cantidad = 0
precio = 0.0

print("===" *30)
print(" === inventario ===... ")
while True:
    
    nombre_producto = input( " ingrese su producto : ")
    while True:
        try:  
            cantidad = int(input(" ingresa la cantidad del producto : "))
            break
        except ValueError:
            print(" ingrese un digito valido, vuelve a intentarlo ")
    while True:
        try:
            precio = float(input(" ingresa el precio del producto : "))
            break
        except ValueError:
            print (" ingresa un digito  valido ")
    
    total= cantidad * precio 
    
    print(" producto ingresado ")
    print(f" tu producto es {nombre_producto} ")
    print (f" la cantidad es de {cantidad} productos de {nombre_producto} ")
    print (f" el valor unitario es ${precio:,.0f} por unidad de {nombre_producto}")
    print(f" valor total es ${total:,.0f}")
    print(" ========================================\n")
    otra_vez = input(" deseas agregar otro producto s/n :")
    if otra_vez == "s":
        continue
    
    