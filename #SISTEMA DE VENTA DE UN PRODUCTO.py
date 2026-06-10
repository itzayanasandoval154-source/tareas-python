#SISTEMA DE VENTA DE UN PRODUCTO


#ENTRADA DE DATOS (input)
nombre_del_cliente = input ("Ingresa tu nombre:")
nombre_del_producto = input ("Ingresa el nombre del producto:")
precio_unitario = float(input("Ingresa el precio unitario: "))
cantidad = int(input("Ingresa la cantidad de productos: "))
forma_de_pago = input("Ingresa tu forma de pago:")
#constantes 
IVA = 0.16
DESCUENTO = 0.10 

#calculos
subtotal = precio_unitario * cantidad
monto_de_descuento = subtotal * DESCUENTO
subtotal_con_descuento = subtotal - monto_de_descuento
monto_iva = subtotal_con_descuento * IVA
total = subtotal_con_descuento + monto_iva

#tipo de dato
tipo_nombre = type(nombre_del_cliente)
tipo_precio = type(precio_unitario)
tipo_producto = type(nombre_del_producto)

#ZARA
#Cento Comercial Nevada Shopping
#av. de las palmeras. 75
#local 220.221
#18100 Armilla, Granada
print('=' * 40)
#Ticket de compra

print("Fecha:09/06/2026     #Hora:10:38 PM")
print("Caja:001             #Empleado: 11234")


print ('=' * 40)

print("SISTEMA DE VENTA DE PRODUCTO")
print(f"cliente: {nombre_del_cliente}")
print(f"producto: {nombre_del_producto}")
print(f"tipo de producto: {tipo_producto}")

print ('=' * 40)
print("resumen de compra")
print(f"precio unitario: ${precio_unitario:.2f}")
print(f"cantidad:   {cantidad}")
print(f"subtotal: ${subtotal:.2f}")
print(f"Descuento 10% -${monto_de_descuento:.2f}")
print(f"IVA 16%: +${monto_iva:.2f}")
print("=" * 40)
print(f"TOTAL: ${total:.2f}")
print("=" * 40)
print(f"forma de pago:[forma_de_pago]")
print("Gracias por su compra")