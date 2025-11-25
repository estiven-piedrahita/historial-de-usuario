#importo el archivo servicios.py
import servicios
inventario= []
def menu():
    #convierto a inventario global
    global inventario
    
    continuacion = True
    while continuacion:# bucle para mostrar el menu y el manejo de errores
        print(""" 
            === MENU PRINCIPAL ===
            1. agregar
            2. mostrar
            3. buscar
            4. actualizar
            5. eliminar
            6. estadisticas
            7. guardar csv
            8. cargar csv
            9. salir
            
            
            """)
        # pido ingresar opcion y valido errores
        opcion = input(" ingresa una opcion (1-9) :  ")
        if opcion not in  ("1","2","3","4","5","6","7","8","9"):
            print(" Error. Ingrese los datos correctamente. ")
            continue

        # llamo las funciones
        if opcion == "1":
            servicios.agregar_producto(inventario)
        elif opcion == "2":
            servicios.mostrar_inventario(inventario)
        elif opcion == "3":
            servicios.buscar_producto(inventario)
        elif opcion == "4":
            servicios.actualizar_producto(inventario)
        elif opcion == "5":
            servicios.eliminar(inventario)
        elif opcion == "6":
            servicios.estadisticas(inventario)
        elif opcion == "7":
            servicios.guardar_csv(inventario)
        elif opcion == "8":
            servicios.cargar_csv(inventario) 
        elif opcion == "9":
            servicios.salir()
            
            
        
            
        
            
        
        
menu()           


        
        

        
