# Diccionario de Datos - Matrimonios INE Guatemala (2012-2022)

## Criterio de clasificación: semántico vs. almacenamiento

Las variables se clasifican según su **significado conceptual**, no según el tipo de dato en que se almacenan. Un código numérico (ej. DEPOCU=1) no implica que la variable sea cuantitativa: el 1 es solo una etiqueta para "Guatemala" y no tiene interpretación numérica intrínseca (no se promedian códigos de departamento).

**Cuantitativas:** El valor tiene significado de magnitud (edad=25 años, año=2020). Se pueden promediar, correlacionar, etc.

**Cualitativas nominales:** Códigos que identifican categorías sin orden (departamento, nacionalidad, pueblo). Solo tienen sentido tablas de frecuencia y moda.

**Cualitativas ordinales:** Códigos con orden natural pero sin magnitud (mes 1<2<...<12, escolaridad Ninguno<Primaria<...<Post Grado). Se pueden ordenar pero la "distancia" entre categorías no es uniforme.

---

## Variables principales y sus interpretaciones

### Ubicación geográfica (cualitativas nominales)

| Código | Variable | Descripción | Interpretación | Clasificación de valores |
|--------|----------|-------------|----------------|---------------------------|
| DEPOCU | Departamento de ocurrencia | Departamento donde tuvo lugar la ceremonia de matrimonio | Refleja la concentración geográfica de los matrimonios; útil para analizar patrones urbanos vs rurales | 1=Guatemala, 2=El Progreso, 3=Sacatepéquez, 4=Chimaltenango, 5=Escuintla, 6=Santa Rosa, 7=Sololá, 8=Totonicapán, 9=Quetzaltenango, 10=Suchitepéquez, 11=Retalhuleu, 12=San Marcos, 13=Huehuetenango, 14=Quiché, 15=Baja Verapaz, 16=Alta Verapaz, 17=Petén, 18=Izabal, 19=Zacapa, 20=Chiquimula, 21=Jalapa, 22=Jutiapa |
| DEPREG | Departamento de registro | Departamento donde se inscribió el matrimonio en el RENAP | Puede diferir de DEPOCU si hubo registro extemporáneo en otra sede | Misma codificación que DEPOCU |
| MUPOCU | Municipio de ocurrencia | Municipio donde ocurrió el matrimonio (código DDMM) | Permite análisis a nivel municipal | Código de 4 dígitos (ej. 0101=Guatemala capital) |
| MUPREG | Municipio de registro | Municipio de inscripción | | Misma estructura que MUPOCU |

### Fecha y temporalidad

| Código | Variable | Tipo semántico | Justificación | Clasificación de valores |
|--------|----------|----------------|---------------|---------------------------|
| AÑOREG | Año de registro | **Cuantitativa** | El año tiene magnitud (2020 > 2019); permite tendencias y promedios | Numérico (2012-2022) |
| AÑOOCU | Año de ocurrencia | **Cuantitativa** | Igual que AÑOREG | 2015-2022 (NA en 2012-2014) |
| MESOCU | Mes de ocurrencia | **Cualitativa ordinal** | 1-12 son códigos de mes; hay orden (Enero<Febrero<...<Diciembre) pero la "distancia" entre meses no es cuantitativa; promediar mes 6 y 12 no tiene sentido | 1=Enero ... 12=Diciembre |
| MESREG | Mes de registro | **Cualitativa ordinal** | Igual que MESOCU | Igual que MESOCU |
| DIAOCU | Día de ocurrencia | **Cuantitativa discreta** | Día 1-31 tiene orden y magnitud; día 15 es "mitad de mes" | Numérico (1-31) |

### Características de los contrayentes

| Código | Variable | Tipo semántico | Justificación | Clasificación de valores |
|--------|----------|----------------|---------------|---------------------------|
| EDADHOM | Edad del hombre | **Cuantitativa** | Edad en años tiene magnitud intrínseca; 30 años es el doble de 15 en sentido temporal | Numérico (18-99); 999=Ignorado |
| EDADMUJ | Edad de la mujer | **Cuantitativa** | Igual que EDADHOM | Igual que EDADHOM |
| ESCHOM | Escolaridad del hombre | **Cualitativa ordinal** | 1-6 son códigos; hay orden (Ninguno<Primaria<...<Post Grado) pero la "distancia" entre niveles no es uniforme | 1=Ninguno, 2=Primaria, 3=Básico, 4=Diversificado, 5=Universitario, 6=Post Grado |
| ESCMUJ | Escolaridad de la mujer | **Cualitativa ordinal** | Igual que ESCHOM | Igual que ESCHOM |
| NACHOM | Nacionalidad del hombre | **Cualitativa nominal** | Códigos de país (320=Guatemala); no hay orden ni magnitud | 320=Guatemala, 840=EEUU, etc. |
| NACMUJ | Nacionalidad de la mujer | **Cualitativa nominal** | Igual que NACHOM | Igual que NACHOM |
| PUEHOM | Pueblo del hombre | **Cualitativa nominal** | 1=Maya, 2=Garífuna, etc.; categorías sin orden intrínseco | 1=Maya, 2=Garífuna, 3=Xinka, 4=Ladino/Mestizo, 5=Otro |
| PUEMUJ | Pueblo de la mujer | **Cualitativa nominal** | Igual que PUEHOM | Igual que PUEHOM |

### Tipo de unión y otros

| Código | Variable | Tipo semántico | Justificación | Clasificación de valores |
|--------|----------|----------------|---------------|---------------------------|
| CLAUNI | Clase de unión | **Cualitativa nominal** | 1, 2, 3 identifican regímenes distintos; no hay orden ni magnitud | 1=Comunidad absoluta, 2=Separación absoluta, 3=Comunidad de gananciales |
| NUNUHO | Número de nupcias del hombre | **Cualitativa ordinal** | 1ª, 2ª, 3ª nupcia tienen orden secuencial; la "distancia" entre 1 y 2 no es la misma que entre 2 y 3 | 1=Primera, 2=Segunda, etc.; 9=Ignorado |
| NUNUMU | Número de nupcias de la mujer | **Cualitativa ordinal** | Igual que NUNUHO | Igual que NUNUHO |
| CIUOHOM | Ocupación del hombre | **Cualitativa nominal** | Códigos CIUO-08 identifican ramas; no hay orden ni magnitud | Códigos (ej. 41=Oficinistas) |
| CIUOMUJ | Ocupación de la mujer | **Cualitativa nominal** | Igual que CIUOHOM | Igual que CIUOHOM |

### Variables opcionales (algunos años)

| Código | Variable | Descripción | Años presentes |
|--------|----------|-------------|----------------|
| GETHOM, GETMUJ | Grupo étnico hombre/mujer | Versión anterior de pueblo (2012) | Solo 2012 |
| OCUHOM, OCUMUJ | Ocupación hombre/mujer | Versión anterior de CIUO (2012) | Solo 2012 |
| AREAG, AREAGOCU | Área geográfica | Urbano/rural de ocurrencia | 2012 (AREAG), 2013-2017 (AREAGOCU) |

### Columna añadida

| Código | Variable | Descripción |
|--------|----------|-------------|
| anio | Año del archivo | Año del archivo .sav fuente (para trazabilidad) |
