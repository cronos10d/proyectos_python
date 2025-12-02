banco= {}

def crear_cuenta():
    print("Crearas tu cuenta en el banco PIX")
    nombre= input("Escriba su nombre completo: ")
    if nombre in banco:
        print("La cuenta ya existe")
        return
    try:
        saldo= int(input("Monto: "))
        usuario= input("Usuario: ")
    except ValueError:
        print("Coloca un valor correcto")
        return
    
    if saldo <= 0 :
        print("El saldo debe ser mayor que cero.")
        return    
    
    banco[usuario]={"saldo": saldo, "nombre": nombre}
    print(f"La cuenta con nombre {nombre}, con el usuario {usuario} fue añadida correctamente")

    
def consultar_saldo():
    usuario= input('¿Escriba su usuario?: ')
    if usuario in banco:
        sald= banco[usuario]['saldo']
        nomb= banco[usuario]['nombre']
        print(f"El saldo de {nomb} es {sald} Bs.")
    else:
        print("No encontramos al usuario, intenta de nuevo")

def depositar():
    usu= input("Eligió depositar dinero a su cuenta. Escriba su usuario: ")
    if usu in banco:
        print("Usuario encontrado")
        try:
            n= int(input("¿Cuánto desea depositar? "))
        except:
            print("Debes ingresar valores numéricos")
            return
            
        if n<=0:
            print("Ingresa un monto mayor a 0")
            return
    
        banco[usu]['saldo'] += n
        print(f"Se actualizo correctamente tu saldo a {banco[usu]['saldo']}")
    else:
        print("El usuario no existe")
    
        
def retirar():
    usua= input("Eligió retirar dinero de su cuenta. Escriba su usuario: ")
    if usua in banco:
        print("Usuario encontrado")
        try:
            n= int(input("¿Cuánto desea retirar? "))
        except:
            print("Debes ingresar valores numéricos")
            return
            
        if n<=0:
            print("Ingresa un monto mayor a 0")
            return
        
        if n>banco[usua]['saldo'] :
            print("Fondos insuficientes")
            return
    
        banco[usua]['saldo'] -= n
        print(f"Se actualizo correctamente tu saldo a {banco[usua]['saldo']}")
    else:
        print("El usuario no existe")
    

def mostrar_cuentas():
    print("LISTA DE CUENTAS EN EL BANCO PIX")
    if len(banco)==0:
        print("No existen cuentas creadas vigentes ")
    else:
        for cuenta in banco:
                nombre= banco[cuenta]['nombre']
                saldo= banco[cuenta]['saldo']
                print(f"Nombre {nombre} | Saldo: {saldo} | ")
                print("-" * 50)
    

def salir():
    
    with open("cuentas.txt", "w") as f:
        f.write("Usuario | Nombre | Saldo\n")
        for usuario, datos in banco.items():
            f.write(f"{usuario},{datos['nombre']},{datos['saldo']}\n")
            

    print("Se descargo el archivo.")
    exit()
    pass


while True:
    print("=" * 50)
    print("BIENVENIDO AL BANCO ECHOS")
    print("1. Crear cuenta")
    print("2. Consultar saldo")
    print("3. Depositar dinero")
    print("4. Retirar dinero")
    print("5. Mostrar todas las cuentas")
    print("6. Salir")
    print("=" * 50)

    
    try:
        n=int(input("¿Qué actividad desea realizar? "))
    except ValueError:
        print("Elige un número de la lista")
        continue
    
    if n==1:
        crear_cuenta()
        continue
    elif n==2:
        consultar_saldo()
        continue
    elif n==3:
        depositar()
        continue
    elif n==4:
        retirar()
        continue
    elif n==5:
        mostrar_cuentas()
        continue
    elif n==6:
        salir()
        break
    else:
        print("Opción no valida")




    
