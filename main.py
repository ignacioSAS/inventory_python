from funcions import new_product
from funcions import inventario
from funcions import reporte_inventario
productos = {}

print('INVENTARIO PRODUCTOS')
print('MENU \n1.- Guardar productos.  \n2.- Realizar inventario. \n3.- Reporte de inventario.')

opcion = str(input('Selecciona una opcion de menu: '))

if opcion == '1':
    new_product(productos)

elif opcion == '2':
    inventario(productos)

elif opcion == '3':
    reporte_inventario(productos)


