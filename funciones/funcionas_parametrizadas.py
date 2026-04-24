""" 
    Son funciones que aceptan uno o mas 
    parametros como entrada
"""

def  Saludar(nombre, apellido):
    print("-------------------")
    print(f"Buenos tardes {nombre} - {apellido} !")
    
nombre = input("Ingrese su nombre: ")
apellido= input("Ingrese su apellido: ")

Saludar(nombre, apellido)

    