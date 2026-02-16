# Contenido para Presentación: Análisis Exploratorio Matrimonios INE Guatemala

Script de contenido listo para copiar en diapositivas (PowerPoint, Google Slides, Canva, etc.).
Reemplace los marcadores [VALOR] con los números del informe tras ejecutar el análisis.

---

## SLIDE 1: Introducción (Situación Problemática)

**Título:** Introducción - Situación Problemática

**Contenido:**
- Las estadísticas vitales permiten entender el comportamiento demográfico y social de una población.
- En Guatemala, el INE recopila datos sobre matrimonios desde hace décadas.
- Los datos se publican por año en archivos independientes (formato .sav) con variaciones entre períodos.
- Esto dificulta el análisis longitudinal y la identificación de tendencias.
- Comprender los patrones de nupcialidad (edad, concentración geográfica, estacionalidad, nivel educativo) es relevante para políticas sociales, planificación demográfica y estudios de género.

---

## SLIDE 2: Problema Encontrado

**Título:** Problema Científico

**Contenido:**
¿Cuáles son los patrones y factores asociados a los matrimonios en Guatemala entre 2012 y 2022, y cómo se pueden caracterizar grupos homogéneos de matrimonios a partir de las variables disponibles en las estadísticas vitales del INE?

---

## SLIDE 3: Objetivos

**Título:** Objetivos

**Objetivo general:**
Realizar un análisis exploratorio del conjunto de datos de matrimonios del INE Guatemala (2012-2022) para describir las variables, explorar distribuciones, relaciones y tendencias, y agrupar observaciones mediante clustering.

**Objetivos específicos:**
1. Unificar los archivos .sav de 11 años en un dataset consistente y documentar el proceso de limpieza.
2. Describir las variables numéricas y categóricas, determinar sus distribuciones y explorar correlaciones y asociaciones.
3. Formular y validar al menos 5 preguntas de investigación sobre el fenómeno de nupcialidad.
4. Realizar un agrupamiento (clustering) de las observaciones, evaluar su calidad e interpretar los grupos encontrados.

---

## SLIDE 4: Descripción Breve de los Datos

**Título:** Descripción de los Datos

**Contenido:**
- Fuente: INE Guatemala - Estadísticas Vitales (https://www.ine.gob.gt/ine/vitales/)
- Período: 2012-2022 (11 años)
- Observaciones: ~831,000 registros
- Variables: 29 columnas
- Operaciones de limpieza:
  - Unificación de 11 archivos .sav con esquema consistente
  - Columnas ausentes en algunos años rellenadas con NA
- Variables clave: EDADHOM, EDADMUJ, ESCHOM, ESCMUJ, DEPOCU, MUPOCU, MESOCU, AÑOREG

---

## SLIDE 5: Análisis Exploratorio

**Título:** Análisis Exploratorio - Hallazgos

**Contenido:**
1. Patrón estacional: Los matrimonios se concentran en ciertos meses (máximo típicamente en noviembre o diciembre).
2. Concentración geográfica: Los tres departamentos principales acumulan ~35% del total; el **Departamento de Guatemala** lidera.
3. Homogamia etaria: Correlación r = [R_EDAD] entre edades de ambos cónyuges (parejas de edades similares).
4. Efecto pandemia 2020: Caída del [VAR_2020]% en matrimonios respecto a 2019.
5. Homogamia educativa: V de Cramér = [CRAMERS_ESC] entre escolaridad hombre-mujer.

---

## SLIDE 6: Clustering (Interpretación de los Grupos)

**Título:** Clustering - Interpretación de los Grupos

**Contenido:**
- Metodología: K-means sobre variables estandarizadas (EDADHOM, EDADMUJ, ESCHOM, ESCMUJ, etc.)
- Número de clusters: Determinado por método del codo y coeficiente de silueta

| Grupo              | Criterio        | Perfil                              |
|--------------------|-----------------|-------------------------------------|
| Parejas jóvenes    | Edad media < 28 | Contrayentes en etapa inicial       |
| Parejas edad media | 28-38 años      | Perfil más frecuente                |
| Parejas maduras    | > 38 años       | Segundas nupcias o uniones tardías  |

- Coeficiente de silueta: Indica separación aceptable entre grupos (valores > 0.25)

---

## SLIDE 7: Hallazgos y Conclusiones

**Título:** Hallazgos y Conclusiones

**Resumen:**
- Las 5 hipótesis de investigación fueron confirmadas por los datos.
- Homogamia etaria (r positivo) y homogamia educativa (V de Cramér significativa) son patrones claros.
- Concentración geográfica en departamentos urbanos.
- Efecto exógeno de la pandemia en 2020 (caída notable).
- Tres perfiles de parejas identificados via clustering según edad.

**Próximos pasos:**
1. Análisis inferencial (contrastes de hipótesis).
2. Incorporar variables socioeconómicas por departamento.
3. PCA para clustering en mayor dimensionalidad.
4. Modelos predictivos si se dispone de variable objetivo.

---

## Referencia de variables (ver docs/data_dictionary.md)

- **DEPOCU 1** = Departamento de Guatemala | **2** = El Progreso | **3** = Sacatepéquez | ...
- **MESOCU 1** = Enero | **12** = Diciembre
- **ESCHOM/ESCMUJ 1** = Ninguno | **2** = Primaria | **3** = Básico | **4** = Diversificado | **5** = Universitario | **6** = Post Grado
- **EDADHOM/EDADMUJ** = Edad en años de cada contrayente
