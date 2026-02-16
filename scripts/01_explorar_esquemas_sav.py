# ============================================================================
# Script 01: Exploración de esquemas de archivos .sav (matrimonios INE)
# Objetivo: Caracterizar columnas, tipos y diferencias entre años 2012-2022
# ============================================================================

import os
import json
from pathlib import Path

try:
    import pyreadstat
    import pandas as pd
except ImportError:
    print("Instale: pip install pyreadstat pandas")
    raise

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data matrimonios"
DOCS_DIR = PROJECT_ROOT / "docs"

DOCS_DIR.mkdir(exist_ok=True)

sav_files = sorted(DATA_DIR.glob("*.sav"))
if not sav_files:
    raise FileNotFoundError(f"No se encontraron archivos .sav en {DATA_DIR}")

def get_year(path):
    return int(path.stem)

schemas = []
all_columns_set = set()
columns_by_year = {}

for p in sav_files:
    year = get_year(p)
    try:
        df, meta = pyreadstat.read_sav(str(p), user_missing=True)
        n_rows = len(df)
        cols = list(df.columns)
        dtypes = {c: str(df[c].dtype) for c in cols}
        schemas.append({
            "anio": year,
            "n_rows": n_rows,
            "n_cols": len(cols),
            "columns": cols,
            "dtypes": dtypes
        })
        all_columns_set.update(cols)
        columns_by_year[year] = set(cols)
    except Exception as e:
        schemas.append({"anio": year, "error": str(e)})

# Columnas comunes (intersección)
years_ok = [s["anio"] for s in schemas if "columns" in s]
common_cols = set.intersection(*[columns_by_year[y] for y in years_ok]) if years_ok else set()

# Columnas no presentes en todos los años
col_presence = []
for col in sorted(all_columns_set):
    yrs = [y for y in years_ok if col in columns_by_year[y]]
    n_years = len(yrs)
    if n_years < len(years_ok):
        col_presence.append({"col": col, "n_anios": n_years, "anios": yrs})

# Reporte
print("=== RESUMEN POR AÑO ===")
for s in schemas:
    if "error" in s:
        print(f"  {s['anio']}: ERROR - {s['error']}")
    else:
        print(f"  {s['anio']}: {s['n_rows']} filas, {s['n_cols']} columnas")

print(f"\n=== COLUMNAS COMUNES ({len(common_cols)} en todos los años) ===")
for c in sorted(common_cols):
    print(f"  {c}")

print("\n=== COLUMNAS NO PRESENTES EN TODOS LOS AÑOS ===")
if col_presence:
    for item in col_presence:
        print(f"  {item['col']}: en {item['n_anios']} años -> {item['anios']}")
else:
    print("  Todas las columnas están en todos los años.")

# Guardar auditoría
audit = {
    "schemas": [{k: v for k, v in s.items() if k != "dtypes"} for s in schemas],
    "common_columns": sorted(common_cols),
    "all_columns": sorted(all_columns_set),
    "col_presence": col_presence
}

with open(DOCS_DIR / "audit_esquemas.json", "w", encoding="utf-8") as f:
    json.dump(audit, f, indent=2, ensure_ascii=False)

with open(DOCS_DIR / "audit_esquemas.txt", "w", encoding="utf-8") as f:
    f.write("AUDITORÍA DE ESQUEMAS - Matrimonios INE (2012-2022)\n")
    f.write(f"Fecha: {pd.Timestamp.now()}\n\n")
    f.write("Resumen por año:\n")
    for s in schemas:
        f.write(f"  {s}\n")
    f.write(f"\nColumnas comunes: {len(common_cols)}\n")
    f.write("\n".join(sorted(common_cols)))
    f.write("\n\nColumnas con presencia incompleta:\n")
    for item in col_presence:
        f.write(f"  {item['col']}: {item['anios']}\n")

print(f"\nAuditoría guardada en {DOCS_DIR}/audit_esquemas.txt y audit_esquemas.json")
