def puntuacion(notas):
    if notas >= 90:
        return "aporbasto con 90 o mayor"
    elif notas >=70:
        return "aprobaste de pedo"
    elif notas <=60:
        return"desaprobaste"
    else:
        return "tenes que recuperar"



def sumations ( suma):
    pedro = 23
    DIos = 93      
    dios_verdadero = pedro + DIos + suma 
    return dios_verdadero
    
    
def recorrido(dios_verdadero):
    arreglo_demoniaco = [12, 32, 1, 23, 4, 5, 67, 90, dios_verdadero]
    
    arreglo_ordenado = sorted(arreglo_demoniaco)
    
    for numero in arreglo_ordenado:
        print(numero)