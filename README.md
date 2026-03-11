# ETL con Python para datos de E-commerce

Pipeline de datos desarrollado en Python para procesar información de un entorno e-commerce, aplicar limpieza sobre datos crudos y generar salidas útiles para análisis de ventas.

## 🛒 Contexto del proyecto
Este proyecto toma archivos fuente en formato CSV, los prepara mediante transformaciones básicas de calidad de datos y produce datasets limpios orientados a análisis.

El flujo sigue la lógica ETL:

- **Extract:** lectura de archivos de entrada
- **Transform:** limpieza, conversión de tipos y validaciones
- **Load:** exportación de resultados procesados

## 🎯 Qué resuelve
Este pipeline busca cubrir tareas comunes de preparación de datos, por ejemplo:

- depuración de registros incompletos
- control de duplicados
- normalización de tipos de datos
- generación de métricas de negocio
- creación de outputs reutilizables para análisis posterior

## ⚙️ Stack utilizado
- Python 3
- Pandas
- PyArrow

## 📥 Fuente de datos
El proyecto trabaja con archivos CSV ubicados en la carpeta `data/`.

Entre los archivos principales se encuentran:

- `ecommerce_orders.csv`
- `ecommerce_order_items.csv`
- `ecommerce_customers.csv`
- `ecommerce_products.csv`

## 🧹 Transformaciones aplicadas
Durante el procesamiento se realizaron tareas como:

- revisión inicial de estructura y contenido
- identificación de valores nulos
- eliminación de registros con campos críticos faltantes
- detección y eliminación de duplicados
- conversión de fechas a formato datetime
- conversión de variables numéricas para análisis
- preparación de salidas agregadas

## 📊 Resultados generados
Como salida del pipeline se obtienen archivos orientados a análisis de ventas:

- `ventas_por_cliente.csv` → total gastado y número de órdenes por cliente
- `ventas_por_mes.csv` → evolución de ventas agrupadas por mes
- `orders_clean.parquet` → dataset limpio en formato optimizado

## 🧠 Decisiones técnicas
Algunas decisiones de limpieza aplicadas en el proyecto:

- se eliminaron filas sin `customer_id`, `product_id` o `total` por ser campos esenciales
- se removieron duplicados por `order_id`, conservando el registro más reciente
- se transformó `order_date` a formato fecha
- se convirtieron campos como `total` y `quantity` a tipos numéricos

## ▶️ Ejecución
### 1. Clonar el repositorio
```bash
git clone https://github.com/alvarorobleses/etl-con-python-ecommerce.git
cd etl-con-python-ecommerce
```

### 2. Instalar dependencias
```bash
pip install pandas pyarrow
```

### 3. Ejecutar el pipeline
```bash
python etl.py
```

## 📁 Estructura del repositorio
```bash
etl-con-python-ecommerce/
├── data/
│   └── ecommerce_*.csv
├── output/
│   ├── ventas_por_cliente.csv
│   ├── ventas_por_mes.csv
│   └── orders_clean.parquet
├── etl.py
└── README.md
```

## 📌 Valor del proyecto
Este trabajo permite practicar fundamentos importantes de Data Engineering, especialmente en:

- lectura y manipulación de datos tabulares
- limpieza y preparación de datasets
- diseño básico de pipelines ETL
- generación de datasets listos para consumo analítico

## 🔄 Próximas mejoras
- dividir el script en funciones reutilizables
- agregar validaciones automáticas de calidad
- incorporar logging del proceso
- parametrizar rutas de entrada y salida
- cargar resultados en PostgreSQL
- automatizar la ejecución del pipeline

## 👤 Autor
**Alvaro Victor Robles Espinoza**
