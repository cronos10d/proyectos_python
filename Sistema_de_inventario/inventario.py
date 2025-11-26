inventario= {}

def agregar_producto():
    nombre=input("Nombre del producto: ").lower()
    if nombre in inventario:
        print("El producto ya existe")
        return
    try:
        cantidad= int(input("Cantidad: "))
        precio= float(input("Precio: "))
    except ValueError:
        print("Debes ingresar valores numéricos")
        return
    
    if cantidad <= 0 or precio <= 0:
        print("La cantidad y el precio deben ser mayores que cero.")
        return
    
    inventario[nombre]={"cantidad": cantidad, "precio": precio}
    print(f"El producto {nombre} fue añadido correctamente")
    
def editar_producto():
    editN= input("¿Qué producto deseas cambiar? ").lower()
    if editN in inventario:
        print(f"El producto {editN} tiene actualmente {inventario[editN]['cantidad']} unidades y su precio es {inventario[editN]['precio']}")
        
        try:
            nueva_cantidad= int(input("Cantidad nueva: "))
            nuevo_precio= float(input("Precio nuevo: "))
        except ValueError:
            print("Debes ingresar valores numéricos")
            return
        
        if nueva_cantidad <= 0 or nuevo_precio <= 0:
            print("La cantidad y el precio deben ser mayores que cero.")
            return
        
        inventario[editN]['cantidad']=nueva_cantidad
        inventario[editN]['precio']=nuevo_precio
        print(f"Producto {editN} actualizado correctamente")
    else:
        print("El producto no existe")

    
def eliminar_producto():
    elimN= input("¿Qué producto deseas eliminar? ").lower()
    if elimN in inventario:
        res= input("¿Seguro desea eliminar el producto? (S/N)").lower()
        if res=="s":
            del inventario[elimN]
            print("Producto eliminado correctamente")
        elif(res=="n"):
            print("Operación cancelada")
            return
    else:
        print("El producto no existe")

    
def mostrar_inventario():
    print("\n=== INVENTARIO ACTUAL ===")
    if len(inventario)==0:
        print("El inventario está vacío.")
    else:
        for prod in inventario:
            nombre= prod
            cantidad= inventario[prod]['cantidad']
            precio= inventario[prod]['precio']
            print(f"Producto: {nombre} | Cantidad: {cantidad} | Precio: {precio}")
            print("-" * 50)
    
def valor_total():
    total=0
    for prod in inventario:
        nombre= prod
        cantidad= inventario[prod]['cantidad']
        precio= inventario[prod]['precio']
        vt= cantidad*precio
        print(f"Producto: {nombre} | Cantidad: {cantidad} | Precio: {precio} | Valor Total: {vt} Bs.")
        total += vt
    print(f"El valor total del inventario es: {total} Bs.")
        
        
def sal():
    with open("inventario.txt", "w") as f:
        f.write("Nombre | Cantidad | Precio\n")
        for producto, datos in inventario.items():
            f.write(f"{producto},{datos['cantidad']},{datos['precio']}\n")

    print("Se descargo el archivo. Gracias por usar el sistema")
    exit()
    
# =============================
# Menú principal
# =============================

while True:
        print("Menu")
        print("1= Agregar Producto")
        print("2= Editar Producto")
        print("3= Eliminar Producto")
        print("4= Mostrar Inventario")
        print("5= Valor Total")
        print("6= Salir")
        
        try:
            resp= int(input("Elige una opción: "))
        except ValueError:
            print("Selecciona un número valido")
            continue
        
        if resp==1:
            agregar_producto()
            continue
        elif resp==2:
            editar_producto()
            continue
        elif resp==3:
            eliminar_producto()
            continue
        elif resp==4:
            mostrar_inventario()
            continue
        elif resp==5:
            valor_total()
            continue
        elif resp==6:
            sal()
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
        
        




        
        
