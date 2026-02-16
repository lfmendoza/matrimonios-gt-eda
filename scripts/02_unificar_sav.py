# ============================================================================
# Script 02: Unificación de archivos .sav (matrimonios INE 2012-2022)
# Produce: matrimonios_2012_2022.csv con esquema consistente
# ============================================================================

import json
from pathlib import Path

import pandas as pd
import pyreadstat

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data matrimonios"
DOCS_DIR = PROJECT_ROOT / "docs"
OUTPUT_PATH = PROJECT_ROOT / "data matrimonios" / "matrimonios_2012_2022.csv"

# Esquema unificado: todas las columnas que aparecen en al menos un año
# Orden: comunes primero, luego opcionales por frecuencia de aparición
UNIFIED_COLUMNS = [
    "AÑOREG", "CLAUNI", "DEPOCU", "DEPREG", "DIAOCU", "EDADHOM", "EDADMUJ",
    "ESCHOM", "ESCMUJ", "MESOCU", "MESREG", "MUPOCU", "MUPREG", "NACHOM", "NACMUJ",
    "CIUOHOM", "CIUOMUJ", "PUEHOM", "PUEMUJ",
    "AÑOOCU", "NUNUHO", "NUNUMU",
    "AREAGOCU", "AREAG", "GETHOM", "GETMUJ", "OCUHOM", "OCUMUJ"
]
# anio se añade al final

def get_year(path):
    return int(path.stem)

def unify_sav_files():
    sav_files = sorted(DATA_DIR.glob("*.sav"))
    sav_files = [f for f in sav_files if "matrimonios_2012_2022" not in f.name]

    if not sav_files:
        raise FileNotFoundError(f"No se encontraron archivos .sav en {DATA_DIR}")

    dfs = []
    for p in sav_files:
        year = get_year(p)
        try:
            df, meta = pyreadstat.read_sav(str(p), user_missing=True)
        except Exception as e:
            raise RuntimeError(f"Error leyendo {p}: {e}") from e

        df["anio"] = year

        # Reindexar: columnas presentes se mantienen; ausentes se rellenan con NA
        final_cols = UNIFIED_COLUMNS + ["anio"]
        df = df.reindex(columns=final_cols)
        dfs.append(df)

    merged = pd.concat(dfs, ignore_index=True, sort=False)

    # Asegurar orden de columnas
    out_cols = UNIFIED_COLUMNS + ["anio"]
    merged = merged.reindex(columns=[c for c in out_cols if c in merged.columns])

    return merged

if __name__ == "__main__":
    merged = unify_sav_files()

    # Guardar CSV (UTF-8 para compatibilidad)
    merged.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

    print(f"Dataset unificado guardado en: {OUTPUT_PATH}")
    print(f"  Filas: {len(merged)}")
    print(f"  Columnas: {len(merged.columns)}")
    print(f"  Años: {sorted(merged['anio'].dropna().unique())}")
