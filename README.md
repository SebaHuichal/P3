# 📘 Resumen del Flujo de Proyecto 3 (Lecciones 1 a 6)

## 🎯 Visión General del Proyecto
El objetivo principal de este proyecto ha sido simular un ciclo completo de vida de los datos para un E-commerce ficticio. El flujo abarca desde la **generación sintética** de la información hasta la **preparación de entregables finales** para análisis de negocio, pasando por etapas críticas de integración, limpieza y transformación .

---

## 🛠️ Desglose por Lección

### 1️⃣ Lección 1: Generación de Datos con NumPy
**Objetivo:** Crear un dataset sintético realista utilizando distribuciones estadísticas para simular el comportamiento de clientes y transacciones.

* **Herramientas Clave:** `NumPy` (Manejo eficiente de arrays y generación aleatoria).
* **Procesos Principales:**
    * **Configuración Inicial:** Definición de una semilla (`seed=42`) para garantizar la reproducibilidad de los datos aleatorios.
    * **Perfilamiento de Clientes:** Generación de 500 clientes con atributos como nombres (vectorizados), ciudades (con probabilidades ponderadas) y comportamiento de compra modelado con distribuciones de **Poisson** (frecuencia) y **Lognormal** (gasto).
    * **Generación de Transacciones:** Creación de un historial de compras detallado. Se utilizó la distribución **Dirichlet** para desglosar el gasto total de un cliente en múltiples transacciones individuales con montos variables.
* **Salida (Output):** Archivos binarios optimizados (`.npy`) conteniendo IDs, nombres, montos y fechas.

### 2️⃣ Lección 2: Manipulación Inicial con Pandas
**Objetivo:** Estructurar los datos crudos generados en vectores numéricos dentro de un formato tabular (DataFrame).

* **Herramientas Clave:** `Pandas`.
* **Procesos Principales:**
    * **Reconstrucción:** Carga de los archivos `.npy` y regeneración de vínculos entre clientes y transacciones mediante la misma semilla aleatoria.
    * **Creación del DataFrame Maestro:** Unificación de los arrays en una tabla central y cruce inicial (Merge) para asignar nombres a los IDs de clientes.
    * **Exploración (EDA):** Inspección visual (`head`, `tail`) y estadística descriptiva (`describe`) para validar la coherencia de los datos (ej. verificar mínimos, máximos y promedios).
* **Salida (Output):** Archivo `transacciones_preliminar.csv`.

### 3️⃣ Lección 3: Integración de Fuentes de Datos
**Objetivo:** Enriquecer el dataset transaccional integrando información de múltiples fuentes externas (Archivos locales y Web).

* **Herramientas Clave:** `Pandas`, `read_html` (Simulación de Scraping).
* **Fuentes Integradas:**
    1.  **Transacciones:** El CSV generado en la lección anterior.
    2.  **Clientes VIP (Excel):** Archivo con segmentación de clientes, región y categoría.
    3.  **Dólar Observado (Web/CSV):** Extracción de datos históricos del SII (simulada y guardada como CSV sucio) para conversión de divisas.
* **Procesos Principales:**
    * **Limpieza "In-flight":** Procesamiento del archivo del dólar para corregir formatos de fecha y números (eliminación de filas "Promedio").
    * **Unificación (Merges):** Cruce de las transacciones con los datos de clientes (Left Join por ID) y con el valor del dólar (Left Join por Fecha).
* **Salida (Output):** Archivo `transacciones_consolidado_sucio.csv`.

### 4️⃣ Lección 4: Limpieza de Datos (Data Cleaning)
**Objetivo:** Asegurar la calidad de la información mediante la detección y corrección de errores, nulos y anomalías.

* **Herramientas Clave:** `Pandas`, `SciPy` (Estadística).
* **Estrategias de Limpieza:**
    * **Gestión de Nulos:**
        * *IDs Críticos:* Eliminación de filas sin identificador.
        * *Montos:* Imputación usando la **Mediana** (para evitar sesgos por valores extremos).
        * *Categóricas (Región/Categoría):* Imputación usando la **Moda**.
        * *Series Temporales (Dólar):* Relleno mediante **Forward Fill** (`ffill`) para cubrir fines de semana y feriados.
    * **Detección de Outliers:** Aplicación del método **Z-Score**. Se eliminaron transacciones que desviaban más de 3 desviaciones estándar del promedio, consideradas anomalías o errores.
* **Salida (Output):** Archivo `transacciones_final_sin_outliers.csv`.

### 5️⃣ Lección 5: Data Wrangling y Enriquecimiento
**Objetivo:** Transformar y crear nuevas variables para potenciar el análisis de negocio.

* **Herramientas Clave:** `Pandas` (Apply, Map, Cut).
* **Transformaciones:**
    * **Estandarización de Tipos:** Conversión de fechas a objetos `datetime`, limpieza de strings (títulos, espacios) y optimización de memoria convirtiendo textos repetitivos a `category`.
    * **Ingeniería de Características (Feature Engineering):**
        * Cálculo de **IVA** (19%) y conversión de montos a **USD**.
        * Creación de variable **Estación** (Verano, Otoño, etc.) basada en el mes de la transacción.
    * **Discretización (Binning):** Segmentación de la variable continua `Monto` en rangos categóricos (`Bajo`, `Medio`, `Alto`, `Muy Alto`) para facilitar el análisis.
* **Salida (Output):** Archivo Maestro `transacciones_final.csv`.

### 6️⃣ Lección 6: Agregación y Reportes
**Objetivo:** Estructurar los datos para la toma de decisiones mediante resúmenes ejecutivos y formatos aptos para visualización.

* **Herramientas Clave:** `Pandas` (GroupBy, Pivot, Melt).
* **Técnicas Aplicadas:**
    * **Agrupamiento (GroupBy):** Generación de KPIs por Región (Venta Total, Ticket Promedio, N° Transacciones).
    * **Pivoteo:** Creación de matrices de doble entrada (Región vs. Categoría) para análisis cruzado.
    * **Transformación Tidy (Melt):** Reestructuración de la tabla a formato largo para compatibilidad con herramientas de visualización.
    * **Enriquecimiento Final:** Cruce con metas comerciales y gerentes regionales, y concatenación de nuevas ventas recientes al dataset histórico.
* **Salida (Entregable Final):** Archivos `entregable_final.csv` y `entregable_final.xlsx` listos para dashboarding.

---

## 🏁 Conclusión
El flujo ha transformado datos crudos y dispersos en un **activo de información confiable**. Se ha pasado de vectores numéricos abstractos a un dataset de negocio enriquecido, limpio y segmentado, listo para alimentar dashboards de inteligencia de negocios o modelos predictivos.
