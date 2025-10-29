vehiculo = [0]
cantidad = 0
def cargar_vehiculos(vehiculo):
    cantidad = int(input("Ingrese la cantidad de usuarios a cargar: "))
    
    vehiculo *= (cantidad * 5)
    cont = 5
        
    
    for i in range(cantidad):
        marca = input(f"Ingrese patente del vehiculo n° {i +1}: ")
        patente = input(f"Ingrese marca del vehiculo n° {i +1}: ")
        modelo = input(f"Ingrese modelo del vehiculo n° {i +1}: ")
        año = int(input(f"Ingrese año del vehiculo n° {i +1}: "))
        horas_estacionado = int(input(f"Ingrese horas del vehiculo n° {i +1}: "))
        
        if vehiculo[0] == 0:
            vehiculo[0] = marca
            vehiculo[1] = patente
            vehiculo[2] = modelo
            vehiculo[3] = año
            vehiculo[4] = horas_estacionado
        else:
            vehiculo[cont] = marca
            vehiculo[cont + 1] = patente
            vehiculo[cont + 2] = modelo
            vehiculo[cont + 3] = año
            vehiculo[cont + 4] = horas_estacionado
            cont += 5
    return cantidad, horas_estacionado, marca

def buscar_patente(vehiculo):
    cont = 0
    contador = 0
    pregunta_patente = input("Ingrese la patente que esta buscando: ")
    for i in range(cant):
        if pregunta_patente == vehiculo[1+cont]:
            print(vehiculo[0 + cont], vehiculo[1 + cont], vehiculo[2 + cont], vehiculo[3 + cont], vehiculo[4 + cont])
            contador +=1
        else:
            cont += 5
    if contador == 0:
        print("patente no encontrada.")

def mas_horas_estacionadas(vehiculo):
    cont = 0
    may_hora = 0
    for i in range(cant):
        if vehiculo[4 + cont] > may_hora:
            may_hora = vehiculo[4 + cont]
        cont += 5
    print(f"La mayor hora fue de: {may_hora}")
            
def menos_horas_estacionadas(vehiculo):
    cont = 0
    men_hora = 1000
    for i in range(cant):
        if vehiculo[4 + cont] < men_hora:
            men_hora = vehiculo[4 + cont]
        cont += 5
    print(f"La mayor hora fue de: {men_hora}")
    
def mas_4_horas(vehiculo):
    cont = 0
    for i in range(cant):
        if vehiculo[4 + cont] < 4:
            print(vehiculo[0 + cont], vehiculo[1 + cont], vehiculo[2 + cont], vehiculo[3 + cont], vehiculo[4 + cont])
        cont += 5

def promedio(vehiculo):
    cont = 0
    promedio = 0
    for i in range(cant):
        promedio += vehiculo[4 + cont]
        cont += 5
    print(promedio / cant)
    
def marca_ford(vehiculo):
    contador = 0
    cont = 0
    for i in range(cant):
        if vehiculo[0 + cont] == "ford":
            contador += 1
        cont += 5
while True:
    opciones = input(
    """
    1.Carga informacion del veiculo
    2.Mostrar Lista
    3.buscar vehiculo por patente
    4.Ordenar vehicul por año (descendiente)
    5.vehiculo con más horas estacionado 
    6.vehiculo con menos horas estacionado 
    7.Cantidad de vehiculos con más de 4 horas
    8.Promedio de horas estacionadas
    9.Cantidad de vehiculos con la marca ford
    0.salir del sistema.
    """
    )
    
    match opciones:
        case "0":
            break
        case "1":
            cant, horas, marca = cargar_vehiculos(vehiculo)
        case "2":
            print(vehiculo)
        case "3":
            buscar_patente(vehiculo)
        case "4":
            continue
        case "5":
            mas_horas_estacionadas(vehiculo)
        case "6":
            menos_horas_estacionadas(vehiculo)
        case "7":
            mas_4_horas(vehiculo)
        case "8":
            promedio(vehiculo)
        case "9":
            marca_ford(vehiculo)
    