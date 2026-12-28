"""Validate catalog membership, local class numbering, and curriculum references."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"planificado", "investigado", "redactado", "probado", "validado", "desactualizado"}

def validate():
    inventory = json.loads((ROOT/"catalog/inventory.json").read_text())
    ids, planned = set(), 0
    for row in inventory["repositories"]:
        rid = row["id"]
        if rid in ids:
            raise ValueError(f"ID duplicado: {rid}")
        ids.add(rid)
        folder = ROOT/row["path"]
        if not (folder/"README.md").is_file():
            raise ValueError(f"README ausente: {rid}")
        cur = json.loads((folder/"curriculum.json").read_text())
        if cur["repository_id"] != rid:
            raise ValueError(f"Identidad inconsistente: {rid}")
        blocks = set()
        for block in cur["blocks"]:
            bid = block["id"]
            if bid in blocks:
                raise ValueError(f"Bloque duplicado: {rid} {bid}")
            blocks.add(bid)
            for index, cls in enumerate(block["classes"],1):
                if cls["id"] != f"{bid}-C{index:03d}" or cls["status"] not in STATUSES or not cls["title"].strip():
                    raise ValueError(f"Clase inválida: {rid} {cls}")
                planned += 1
        if row["classes_planned"] != sum(len(b["classes"]) for b in cur["blocks"]):
            raise ValueError(f"Conteo desactualizado: {rid}")
    actual = {p.parent.name for p in (ROOT/"programas").glob("*/curriculum.json")}
    if actual != ids:
        raise ValueError("Programas sin catálogo o catálogo sin programas")
    return len(ids), planned
if __name__ == "__main__":
    print("Validación correcta: %s programas, %s clases del temario." % validate())
