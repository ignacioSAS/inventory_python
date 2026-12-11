import psycopg2

db_config = """
    host = "localhost",
    data_base = "tienda",
    user : "postgres",
    password : "postgres",
    port : 5432
}
"""
try:
    print('Crear nuevo producto')
    nombre_producto('Nombre producto: ').strip()
    precio('Precio de producto: $').numerc()
    categoria('Categoria de producto: ').strip()

    with psycopg2.connect(db_config) as con:
        with conn.cursor() as cur:
            query = "INSERT INTO productos(nombre_producto,precio,categoria) VALUES(%S,%S,%S)"
            valores = (nombre_producto,precio,categoria)

            cur.execute(query,valores)
            con.commit()

except ValueError:
    print('Error de formato')
except Exception as e:
    print(f'Error de almacenado {e}')

def inventario():
    print('Realizar inventario')

def reporte_inventario():
    print('Mostrar reporte')