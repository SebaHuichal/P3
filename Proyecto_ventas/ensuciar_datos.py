import numpy as np
import pandas as pd

# --- PASO 0: CARGAR LOS DATOS ---
try:
    df = pd.read_csv('transacciones_consolidado_sucio.csv')
    print("✅ Archivo cargado correctamente.")
except FileNotFoundError:
    print("❌ ERROR: No encuentro el archivo 'transacciones_consolidado_sucio.csv'.")
    print("Por favor, verifica que el archivo csv esté en la carpeta junto a este script.")
    exit()

print(f"Filas originales: {len(df)}")
print(f"Columnas: {list(df.columns)}")
filas_originales = len(df)
nulos_originales = df.isnull().sum()

np.random.seed(42)

# --- MISIÓN 1: INTRODUCIR VALORES NULOS (NaN) ---
print("\n🔧 Generando valores nulos...")

# 10% de los montos
indices_nulos_monto = df.sample(frac=0.10).index
df.loc[indices_nulos_monto, 'Monto'] = np.nan

# 5% de Nombre_x
indices_nulos_nombre_x = df.sample(frac=0.05).index
df.loc[indices_nulos_nombre_x, 'Nombre_x'] = np.nan

# 3% de Region
indices_nulos_region = df.sample(frac=0.03).index
df.loc[indices_nulos_region, 'Region'] = np.nan

# 4% de Gasto_Promedio
indices_nulos_gasto = df.sample(frac=0.04).index
df.loc[indices_nulos_gasto, 'Gasto_Promedio'] = np.nan

# --- MISIÓN 2: CREAR OUTLIERS (VALORES ATÍPICOS) ---
print("🔧 Creando outliers...")

# 15 transacciones con montos x50
indices_outliers_grandes = df[df['Monto'].notna()].sample(n=15).index
df.loc[indices_outliers_grandes, 'Monto'] = df.loc[indices_outliers_grandes, 'Monto'] * 50

# 5 transacciones con montos negativos
indices_negativos = df[df['Monto'].notna()].sample(n=5).index
df.loc[indices_negativos, 'Monto'] = df.loc[indices_negativos, 'Monto'] * -1

# 3 transacciones con montos = 0
indices_cero = df[df['Monto'].notna()].sample(n=3).index
df.loc[indices_cero, 'Monto'] = 0

# Outliers en Gasto_Promedio (x100)
indices_gasto_outlier = df[df['Gasto_Promedio'].notna()].sample(n=10).index
df.loc[indices_gasto_outlier, 'Gasto_Promedio'] = df.loc[indices_gasto_outlier, 'Gasto_Promedio'] * 100

# Outliers en Frecuencia (x10)
indices_frec_outlier = df.sample(n=8).index
df.loc[indices_frec_outlier, 'Frecuencia'] = df.loc[indices_frec_outlier, 'Frecuencia'] * 10

# --- MISIÓN 3: GENERAR DUPLICADOS ---
print("🔧 Duplicando filas...")

# 50 duplicados exactos
duplicados = df.sample(n=50)
df = pd.concat([df, duplicados], ignore_index=True)

# --- MISIÓN 4: INCONSISTENCIAS EN TEXTO ---
print("🔧 Creando inconsistencias de formato...")

# Espacios extra en Nombre_y
indices_espacios_y = df[df['Nombre_y'].notna()].sample(n=40).index
df.loc[indices_espacios_y, 'Nombre_y'] = '  ' + df.loc[indices_espacios_y, 'Nombre_y'].astype(str) + '   '

# Espacios extra en Nombre_x
indices_espacios_x = df[df['Nombre_x'].notna()].sample(n=30).index
df.loc[indices_espacios_x, 'Nombre_x'] = ' ' + df.loc[indices_espacios_x, 'Nombre_x'].astype(str) + '  '

# Region: algunas en MAYÚSCULAS
indices_region_upper = df[df['Region'].notna()].sample(n=30).index
df.loc[indices_region_upper, 'Region'] = df.loc[indices_region_upper, 'Region'].str.upper()

# Region: algunas en minúsculas
indices_region_lower = df[df['Region'].notna()].sample(n=25).index
df.loc[indices_region_lower, 'Region'] = df.loc[indices_region_lower, 'Region'].str.lower()

# Categoría: inconsistencias (bronce vs Bronce vs BRONCE)
indices_cat_lower = df[df['Categoría'].notna()].sample(n=20).index
df.loc[indices_cat_lower, 'Categoría'] = df.loc[indices_cat_lower, 'Categoría'].str.lower()

indices_cat_upper = df[df['Categoría'].notna()].sample(n=15).index
df.loc[indices_cat_upper, 'Categoría'] = df.loc[indices_cat_upper, 'Categoría'].str.upper()

# --- MISIÓN 5: VALORES IMPOSIBLES ---
print("🔧 Agregando valores imposibles...")

# Fechas futuras
indices_futuro = df.sample(n=5).index
df.loc[indices_futuro, 'Fecha'] = '2030-12-31'

# Fechas antiguas (sospechosas)
indices_antiguo = df.sample(n=3).index
df.loc[indices_antiguo, 'Fecha'] = '1990-01-01'

# Cluster con valores inválidos
indices_cluster_invalido = df.sample(n=10).index
df.loc[indices_cluster_invalido, 'Cluster'] = -1

# Frecuencia = 0 (imposible)
indices_frec_cero = df.sample(n=5).index
df.loc[indices_frec_cero, 'Frecuencia'] = 0

# ID_Cliente = 0 o negativo (inválido)
indices_id_invalido = df.sample(n=7).index
df.loc[indices_id_invalido, 'ID_Cliente'] = 0

# --- MISIÓN 6: CORROMPER VALOR_DOLAR_SUCIO ---
print("🔧 Corrompiendo valores del dólar...")

# Valores de texto
indices_dolar_texto = df[df['Valor_Dolar_Sucio'].notna()].sample(n=10).index
valores_texto = ['ERROR', 'N/A', '---', 'SIN DATO', '???', 'NULL', 'n/d', 'nd', '...', 'X']
df.loc[indices_dolar_texto, 'Valor_Dolar_Sucio'] = valores_texto

# Valores negativos en dólar
indices_dolar_neg = df[df['Valor_Dolar_Sucio'].notna()].sample(n=5).index
df.loc[indices_dolar_neg, 'Valor_Dolar_Sucio'] = '-500.0'

# Valores cero en dólar (sospechoso)
indices_dolar_cero = df[df['Valor_Dolar_Sucio'].notna()].sample(n=3).index
df.loc[indices_dolar_cero, 'Valor_Dolar_Sucio'] = '0.0'

# --- CALCULAR ESTADÍSTICAS FINALES ---
nulos_finales = df.isnull().sum()
nulos_nuevos = nulos_finales - nulos_originales

# --- GUARDAR ARCHIVO ---
nombre_archivo_sucio = 'transacciones_sucio.csv'
df.to_csv(nombre_archivo_sucio, index=False)

# --- REPORTE FINAL ---
print("\n" + "="*70)
print("✅ ¡DATOS ENSUCIADOS CON ÉXITO!")
print("="*70)

print(f"\n📊 RESUMEN GENERAL:")
print(f"  Filas originales: {filas_originales}")
print(f"  Filas finales: {len(df)} (+50 duplicados)")
print(f"  Columnas: {len(df.columns)}")

print(f"\n" + "="*70)
print("📋 TABLA DETALLADA DE PROBLEMAS INTRODUCIDOS")
print("="*70)

# Crear tabla resumen
tabla_resumen = []

# 1. Valores Nulos
tabla_resumen.append(["", "", ""])
tabla_resumen.append(["CATEGORÍA", "TIPO DE PROBLEMA", "CANTIDAD"])
tabla_resumen.append(["-"*20, "-"*40, "-"*10])
tabla_resumen.append(["1. VALORES NULOS", "", ""])
tabla_resumen.append(["", "Monto (10%)", f"{nulos_nuevos['Monto']} nuevos"])
tabla_resumen.append(["", "Nombre_x (5%)", f"{nulos_nuevos['Nombre_x']} nuevos"])
tabla_resumen.append(["", "Region (3%)", f"{nulos_nuevos['Region']} nuevos"])
tabla_resumen.append(["", "Gasto_Promedio (4%)", f"{nulos_nuevos['Gasto_Promedio']} nuevos"])
tabla_resumen.append(["", "Valor_Dolar_Sucio (original)", f"{nulos_finales['Valor_Dolar_Sucio']} total"])

# 2. Outliers
tabla_resumen.append(["", "", ""])
tabla_resumen.append(["2. OUTLIERS", "", ""])
tabla_resumen.append(["", "Montos multiplicados x50", "15"])
tabla_resumen.append(["", "Montos negativos", "5"])
tabla_resumen.append(["", "Montos = 0", "3"])
tabla_resumen.append(["", "Gasto_Promedio x100", "10"])
tabla_resumen.append(["", "Frecuencia x10", "8"])

# 3. Duplicados
tabla_resumen.append(["", "", ""])
tabla_resumen.append(["3. DUPLICADOS", "", ""])
tabla_resumen.append(["", "Filas duplicadas exactas", "50"])

# 4. Inconsistencias de formato
tabla_resumen.append(["", "", ""])
tabla_resumen.append(["4. FORMATO", "", ""])
tabla_resumen.append(["", "Espacios extra en Nombre_x", "30"])
tabla_resumen.append(["", "Espacios extra en Nombre_y", "40"])
tabla_resumen.append(["", "Regiones en MAYÚSCULAS", "30"])
tabla_resumen.append(["", "Regiones en minúsculas", "25"])
tabla_resumen.append(["", "Categorías en minúsculas", "20"])
tabla_resumen.append(["", "Categorías en MAYÚSCULAS", "15"])

# 5. Valores imposibles
tabla_resumen.append(["", "", ""])
tabla_resumen.append(["5. VALORES IMPOSIBLES", "", ""])
tabla_resumen.append(["", "Fechas futuras (2030)", "5"])
tabla_resumen.append(["", "Fechas antiguas (1990)", "3"])
tabla_resumen.append(["", "Cluster = -1 (inválido)", "10"])
tabla_resumen.append(["", "Frecuencia = 0", "5"])
tabla_resumen.append(["", "ID_Cliente = 0 (inválido)", "7"])

# 6. Datos corruptos
tabla_resumen.append(["", "", ""])
tabla_resumen.append(["6. DATOS CORRUPTOS", "", ""])
tabla_resumen.append(["", "Valor_Dolar_Sucio: texto (ERROR, N/A...)", "10"])
tabla_resumen.append(["", "Valor_Dolar_Sucio: negativos", "5"])
tabla_resumen.append(["", "Valor_Dolar_Sucio: ceros", "3"])

# Imprimir tabla
for fila in tabla_resumen:
    if len(fila[0]) > 0 and fila[0][0].isdigit():
        print(f"\n{fila[0]:20} {fila[1]:40} {fila[2]:>10}")
    elif fila[0] == "CATEGORÍA":
        print(f"\n{fila[0]:20} {fila[1]:40} {fila[2]:>10}")
    elif "-" in fila[0]:
        print(f"{fila[0]:20} {fila[1]:40} {fila[2]:>10}")
    elif len(fila[0]) == 0 and len(fila[1]) > 0:
        print(f"  {'':18} {fila[1]:40} {fila[2]:>10}")
    else:
        print(f"{fila[0]:20} {fila[1]:40} {fila[2]:>10}")

print("\n" + "="*70)
print(f"💾 Archivo guardado como: '{nombre_archivo_sucio}'")
print("="*70)

print("\n🎯 DESAFÍO LECCIÓN 4:")
print("   Técnicas a aplicar:")
print("   ✓ Identificación de valores nulos → df.isnull().sum()")
print("   ✓ Imputación (media, mediana, moda, ffill, bfill)")
print("   ✓ Detección de outliers → Método IQR y Z-score")
print("   ✓ Eliminación de duplicados → df.drop_duplicates()")
print("   ✓ Normalización de texto → .strip(), .lower(), .upper()")
print("   ✓ Validación de datos → máscaras booleanas")
print("   ✓ Limpieza de columnas corruptas → conversión de tipos")
print("\n   ¡Mucha suerte con la limpieza! 🚀\n")