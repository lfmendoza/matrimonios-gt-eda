# Proyecto 1 - Data Mining: Matrimonios INE Guatemala

Análisis exploratorio de datos de matrimonios del Instituto Nacional de Estadística (INE) de Guatemala (2012-2022).

## Presentación

Para generar diapositivas HTML desde R:

```r
rmarkdown::render("Presentacion_Matrimonios.Rmd")
```

También existe `contenido_presentacion.md` con el texto organizado por slide para copiar en PowerPoint, Google Slides o Canva.

## Estructura del Proyecto

```
Proyecto 1/
│   ├── 2012.sav ... 2022.sav    # Archivos originales INE
│   └── matrimonios_2012_2022.csv  # Dataset unificado (generado)
├── scripts/
│   ├── 01_explorar_esquemas_sav.py   # Auditoría de esquemas
│   ├── 01_explorar_esquemas_sav.R    # Versión R (alternativa)
│   └── 02_unificar_sav.py            # Unificación a CSV
├── docs/
│   ├── audit_esquemas.json
│   ├── audit_esquemas.txt
│   └── data_dictionary.md
├── Informe_Final_Matrimonios.Rmd     # Reporte principal (PDF)
├── Presentacion_Matrimonios.Rmd      # Diapositivas (HTML ioslides)
├── contenido_presentacion.md         # Texto para copiar a PowerPoint/Google Slides
├── EDA_Matrimonios_Guatemala_INE.Rmd # EDA base de referencia
└── README.md
```

## Requisitos

### Python (para scripts de unificación)

```bash
pip install pyreadstat pandas
```

### R (para el informe)

- R >= 4.0
- Paquetes: `haven`, `dplyr`, `tidyr`, `ggplot2`, `knitr`, `rmarkdown`, `cluster`, `factoextra`
- **Pandoc** (>= 1.12.3) para tejer R Markdown: [pandoc.org](https://pandoc.org)
- **LaTeX** (para PDF): `tinytex` o instalación completa

```r
install.packages(c("haven", "dplyr", "tidyr", "ggplot2", "knitr", "rmarkdown", "cluster", "factoextra", "tinytex"))
tinytex::install_tinytex()  # Si no tiene LaTeX
```

## Uso

### 1. Explorar esquemas (opcional)

```bash
python scripts/01_explorar_esquemas_sav.py
```

### 2. Unificar archivos .sav

```bash
python scripts/02_unificar_sav.py
```

Genera `data matrimonios/matrimonios_2012_2022.csv`.

### 3. Generar reporte

**Por defecto se genera HTML** (no requiere LaTeX):

```r
rmarkdown::render("Informe_Final_Matrimonios.Rmd")
```

O en RStudio: abrir el archivo y hacer clic en "Knit" (Ctrl+Shift+K).

**Para generar PDF** (requiere LaTeX):

```r
rmarkdown::render("Informe_Final_Matrimonios.Rmd", output_format = "pdf_document")
```

Si no tiene LaTeX: `tinytex::install_tinytex()` en R.

El informe puede cargar los datos de dos formas:

- Si existen los archivos .sav originales: los lee y unifica en R (conserva etiquetas SPSS).
- Si existe el CSV unificado: lo carga directamente.

## Datos

Fuente: [INE Guatemala - Estadísticas Vitales](https://www.ine.gob.gt/ine/vitales/).

## Entregables

- **Informe PDF**: Sin código, generado desde `Informe_Final_Matrimonios.Rmd` con `echo = FALSE`.
- **Código**: Scripts en `scripts/` y Rmd.
- **Repositorio**: GitHub.
