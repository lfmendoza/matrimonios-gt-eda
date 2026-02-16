# ============================================================================
# Script 01: Exploración de esquemas de archivos .sav (matrimonios INE)
# Objetivo: Caracterizar columnas, tipos y diferencias entre años 2012-2022
# ============================================================================

library(haven)
library(dplyr)
library(purrr)

# Rutas
data_dir <- file.path("..", "data matrimonios")
sav_files <- list.files(data_dir, pattern = "\\.sav$", full.names = TRUE)

if (length(sav_files) == 0) {
  stop("No se encontraron archivos .sav en: ", data_dir)
}

# Extraer año del nombre del archivo
get_year <- function(path) {
  basename(path) %>% gsub("\\.sav$", "", .) %>% as.integer()
}

# Leer esquema de cada archivo (columnas, tipos, n_filas)
read_schema <- function(path) {
  year <- get_year(path)
  tryCatch({
    df <- haven::read_sav(path, user_na = TRUE)
    tibble(
      anio = year,
      n_rows = nrow(df),
      n_cols = ncol(df),
      columns = list(names(df)),
      column_types = list(sapply(df, function(x) paste(class(x), collapse = ","))
    )
  }, error = function(e) {
    tibble(anio = year, n_rows = NA, n_cols = NA, error = as.character(e))
  })
}

# Ejecutar exploración
schemas <- sav_files %>% map_dfr(read_schema)

# Resumen por año
cat("=== RESUMEN POR AÑO ===\n")
print(schemas %>% select(anio, n_rows, n_cols))

# Todas las columnas únicas
all_columns <- schemas$columns %>% unlist() %>% unique() %>% sort()

# Columnas por año
col_by_year <- schemas %>%
  filter(!is.na(n_cols)) %>%
  mutate(col_str = map_chr(columns, ~paste(sort(.), collapse = " | ")))

# Intersección (columnas comunes a todos los años)
common_cols <- schemas %>%
  filter(!is.na(n_cols)) %>%
  pull(columns) %>%
  reduce(intersect)

cat("\n=== COLUMNAS COMUNES (en todos los años) ===\n")
cat(length(common_cols), "columnas:\n")
print(sort(common_cols))

# Columnas que NO están en todos los años
all_cols_by_year <- map2(schemas$anio, schemas$columns, ~tibble(anio = .x, col = .y)) %>%
  bind_rows() %>%
  filter(anio %in% (schemas %>% filter(!is.na(n_cols)) %>% pull(anio)))

col_presence <- all_cols_by_year %>%
  distinct(anio, col) %>%
  group_by(col) %>%
  summarise(n_anios = n(), .groups = "drop") %>%
  filter(n_anios < 11)

cat("\n=== COLUMNAS NO PRESENTES EN TODOS LOS AÑOS ===\n")
if (nrow(col_presence) > 0) {
  print(col_presence)
  for (c in col_presence$col) {
    yrs <- all_cols_by_year %>% filter(col == !!c) %>% pull(anio) %>% sort()
    cat("  ", c, ": presentes en", paste(yrs, collapse = ", "), "\n")
  }
} else {
  cat("Todas las columnas están en todos los años.\n")
}

# Guardar auditoría para documento
audit_list <- list(
  schemas = schemas,
  common_columns = common_cols,
  all_columns = all_columns,
  col_presence = col_presence
)

saveRDS(audit_list, file.path("..", "docs", "audit_esquemas_sav.rds"))

# Guardar reporte en texto
sink(file.path("..", "docs", "audit_esquemas.txt"))
cat("AUDITORÍA DE ESQUEMAS - Matrimonios INE (2012-2022)\n")
cat("Fecha:", format(Sys.time(), "%Y-%m-%d %H:%M"), "\n\n")
cat("Resumen por año:\n")
print(schemas)
cat("\nColumnas comunes:", length(common_cols), "\n")
cat(paste(sort(common_cols), collapse = "\n"))
cat("\n\nColumnas con presencia incompleta:\n")
print(col_presence)
sink()

cat("\nAuditoría guardada en docs/audit_esquemas.txt y docs/audit_esquemas_sav.rds\n")
