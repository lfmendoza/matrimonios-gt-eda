"""Extrae etiquetas de variables y valores de archivos .sav del INE"""
import pyreadstat
import json
from pathlib import Path

p = Path("data matrimonios/2021.sav")
df, meta = pyreadstat.read_sav(str(p))

var_labels = dict(zip(meta.column_names, meta.column_labels or []))
var_to_label = {}
if hasattr(meta, 'variable_to_label') and meta.variable_to_label and meta.value_labels:
    for var_name, lbl_name in meta.variable_to_label.items():
        if lbl_name in meta.value_labels:
            vl = meta.value_labels[lbl_name]
            var_to_label[var_name] = {str(float(k) if isinstance(k, (int, float)) else k): str(v) for k, v in vl.items()}

out = {"column_labels": var_labels, "value_labels": var_to_label}
Path("docs").mkdir(exist_ok=True)
with open(Path("docs/etiquetas_ine.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print("Saved to docs/etiquetas_ine.json")
if "DEPOCU" in var_to_label:
    print("DEPOCU departments:", var_to_label["DEPOCU"])
