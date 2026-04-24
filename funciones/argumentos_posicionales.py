""" 
    Son argumentos que pasan a un funcion en el mismo orden
"""

def Pagar(producto, cantidad, precio, forma_pago):
    total_pago = int(precio) * int(cantidad)
    print(f"{producto} --- ${precio} x {cantidad} = ${total_pago}")
    print(f"forma de pago: {forma_pago}")
    
    
Pagar("Coca cola 3Lts", 2, 2800, "efectivo")