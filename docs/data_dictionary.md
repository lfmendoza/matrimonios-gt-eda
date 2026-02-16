# Diccionario de Datos - Matrimonios INE Guatemala (2012-2022)

## Esquema unificado

El dataset unificado incluye **todas las columnas** que aparecen en al menos un año, rellenando con `NA` donde no existan.

### Columnas presentes en todos los años (15)

| Variable | Descripción sugerida (según convención INE) | Tipo |
|----------|-------------------------------------------|------|
| AÑOREG | Año de registro | Numérica discreta |
| DEPREG | Departamento de registro | Categórica |
| MUPREG | Municipio de registro | Categórica |
| MESREG | Mes de registro | Categórica/Numérica |
| CLAUNI | Clase de unión (civil/religioso) | Categórica |
| EDADHOM | Edad del hombre | Numérica discreta |
| EDADMUJ | Edad de la mujer | Numérica discreta |
| NACHOM | Nacionalidad del hombre | Categórica |
| NACMUJ | Nacionalidad de la mujer | Categórica |
| ESCHOM | Escolaridad del hombre | Categórica |
| ESCMUJ | Escolaridad de la mujer | Categórica |
| DEPOCU | Departamento de ocurrencia | Categórica |
| MUPOCU | Municipio de ocurrencia | Categórica |
| DIAOCU | Día de ocurrencia | Numérica |
| MESOCU | Mes de ocurrencia | Categórica/Numérica |

### Columnas opcionales (presencia parcial)

| Variable | Años presentes | Años con NA |
|----------|---------------|-------------|
| CIUOHOM | 2013-2022 | 2012 |
| CIUOMUJ | 2013-2022 | 2012 |
| PUEHOM | 2013-2022 | 2012 |
| PUEMUJ | 2013-2022 | 2012 |
| AÑOOCU | 2015-2022 | 2012-2014 |
| NUNUHO | 2015-2022 | 2012-2014 |
| NUNUMU | 2015-2022 | 2012-2014 |
| AREAGOCU | 2013-2017 | 2012, 2018-2022 |
| AREAG | 2012 | 2013-2022 |
| GETHOM | 2012 | 2013-2022 |
| GETMUJ | 2012 | 2013-2022 |
| OCUHOM | 2012 | 2013-2022 |
| OCUMUJ | 2012 | 2013-2022 |

### Columna añadida en la unificación

| Variable | Descripción | Tipo |
|----------|-------------|------|
| anio | Año del archivo fuente | Numérica discreta |

## Decisiones de mapeo

- **Sin renombrado**: Se conservan los nombres originales del INE.
- **Columna anio**: Añadida explícitamente para identificar el año del registro (coincide con AÑOREG en la mayoría de casos).
- **Valores faltantes**: Variables ausentes en un año se rellenan con NA.
- **Tipos**: Se preservan los tipos originales del .sav; las categóricas con value labels se exportan como strings/factores según el lenguaje.
