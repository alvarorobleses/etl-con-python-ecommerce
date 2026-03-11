import pandas as pd
import glob
import os

#Verificación que existen los archivos CSV descargados
archivos = glob.glob('data/ecommerce_*.csv')
if not archivos:
    print("❌ No se encontraron los archivos. Asegurate de descargarlos en la carpeta data/")
    print("   Deberías tener: ecommerce_orders.csv, ecommerce_customers.csv, etc en la carpeta")
else:
    print(f"📂 Archivos encontrados: {len(archivos)}")
    for f in sorted(archivos):
        print(f"  - {os.path.basename(f)}")

#Cargar los CSVs principales
df_orders = pd.read_csv('data/ecommerce_orders.csv')
df_order_items = pd.read_csv('data/ecommerce_order_items.csv')
df_customers = pd.read_csv('data/ecommerce_customers.csv')
df_products = pd.read_csv('data/ecommerce_products.csv')

#Explorar
print(f"\n📈 Resumen:")
print(f"Orders: {len(df_orders)} filas, {len(df_orders.columns)} columnas")
print(f"Order Items: {len(df_order_items)} filas, {len(df_order_items.columns)} columnas")

#Trabajaremos limpiando el dataset de orders
print("\n🔍 Primeras filas de orders:")
print(df_orders.head())
print("\n📋 Info de orders:")
df_orders.info()

#Paso 4: Transformación - Identificación y manejo de datos nulos

# Ver nulos por columnas
    #Tabla orders 
print('\nNulos por columna:')
print(df_orders.isnull().sum()) #Observamos que hay para las columnas de: promotion_id (773) datos NaN, y (823) datos para id_notes, no realizamos acciones, ambas columnas dan información no crítica.

# Campos críticos: No pueden ser datos nulos
df_orders_clean = df_orders.dropna(subset = ['order_id' ,'customer_id', 'order_date'])

# Campos opcionales: Llenado con 0 en campos numéricos opcionales
df_orders_clean['promotion_id'] = df_orders_clean['promotion_id'].fillna(0)
df_orders_clean['notes'] = df_orders_clean['notes'].fillna('')
print('\nNulos por columna (después):')
print(df_orders_clean.isnull().sum())
print(f'\nFilas antes: {len(df_orders)}, después: {len(df_orders_clean)}')

# Paso 5: Transform - Duplicados
sum_duplicated = df_orders_clean.duplicated().sum()
print(f'\nDuplicados exactos:{sum_duplicated}')

#Duplicados por columna específica
duplicated_id = df_orders_clean.duplicated(subset = ['order_id']).sum()
print(f'\nOrder IDs duplicados: {duplicated_id}')

#Eliminar duplicados, manteniniendo el más reciente
df_orders_clean = df_orders_clean.sort_values('order_date').drop_duplicates(subset = ['order_id'], keep= 'last')

# Paso 6: Corrección de tipos de datos
print(f'\nTipos de datos: Orders')
print(df_orders_clean.dtypes)

#Convertir fechas
df_orders_clean['order_date'] = pd.to_datetime(df_orders_clean['order_date'], errors = 'coerce')

#Convertir números
df_orders_clean['total_amount'] = pd.to_numeric(df_orders_clean['total_amount'], errors='coerce')

#Verificar tipos luego de conversión
print("\nTipos de datos (después):")
print(df_orders_clean.dtypes)

print("\nNulos después de conversión de tipos:")
print(df_orders_clean.isnull().sum())

#Paso 7: Transformación - Preguntas de negocio

# A) PREGUNTA 1: Top 5 clientes por gasto total
# Agrupamos por customer_id y sumamos total_amount
customers_orders = pd.merge(df_customers, df_orders_clean, how = 'left', on = 'customer_id')
customers_orders['full_name'] = customers_orders['first_name'] + ' ' + customers_orders['last_name']
ventas_cliente = customers_orders.groupby(['customer_id', 'full_name']).agg({
  'total_amount': 'sum',
  'order_id': 'count'
}).reset_index().rename(columns={'full_name': 'nombre_completo', 'total_amount': 'total_gastado', 'order_id': 'cantidad_ordenes'}) \
    .sort_values(by = 'total_gastado', ascending = False).reset_index(drop = True)

print("\n🏆 Top 5 clientes:")
print(ventas_cliente.head())

# B) PREGUNTA 2: Producto más vendido por cantidad
product_order = df_order_items.merge(df_products, how = 'left', on = 'product_id')
product_max = product_order.groupby(['product_id','product_name'])['quantity'].sum().reset_index() \
    .sort_values(by = 'quantity', ascending = False).reset_index(drop = True)
print("\n📦 Producto más vendido:")
print(f"ID:{product_max['product_id'][0]} | {product_max['product_name'][0]} | {product_max['quantity'][0]} unidades")

# C) PREGUNTA 3: Evolución mensual de ventas
df_orders_clean['mes'] = df_orders_clean['order_date'].dt.to_period('M')
ventas_mes = df_orders_clean.groupby('mes')['total_amount'].sum().reset_index()
ventas_mes.columns = ['mes', 'total_ventas']
print("\n📈 Ventas por mes:")
print(ventas_mes)

# Paso 8: Load - Guardado en CSV
# Creación de la carpeta output si no existe
os.makedirs('output', exist_ok=True)

# Guardado de métricas en CSV
ventas_cliente.to_csv('output/ventas_por_cliente.csv', index=False)
ventas_mes.to_csv('output/ventas_por_mes.csv', index=False)

# Guardado de datos limpios
df_orders_clean.to_csv('output/orders_clean.csv', index=False)

print("✅ Archivos CSV guardados en output/")

# Paso 9: Load - Guardado en Parquet
# Instalar pyarrow en caso de no tenerlo: pip install pyarrow

# Guardado en Parquet
df_orders_clean.to_parquet('output/orders_clean.parquet', index=False)

# Comparación de tamaños
csv_size = os.path.getsize('output/orders_clean.csv') / 1024
parquet_size = os.path.getsize('output/orders_clean.parquet') / 1024

print(f"Tamaño CSV: {csv_size:.1f} KB")
print(f"Tamaño Parquet: {parquet_size:.1f} KB")
print(f"Parquet es {csv_size/parquet_size:.1f}x más chico")