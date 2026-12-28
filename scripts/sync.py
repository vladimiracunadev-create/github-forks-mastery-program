"""Read public forks and produce a review-only diff; never mutate source programs."""
import argparse
import json
import os
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]

def request_json(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "fork-mastery-inventory"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=35) as response:
        return json.load(response)

def list_forks(owner, fetch=request_json):
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", owner):
        raise ValueError("Propietario inválido")
    found = {}
    page = 1
    while True:
        query = urlencode({"type": "owner", "per_page": 100, "page": page, "sort": "full_name", "direction": "asc"})
        items = fetch(f"https://api.github.com/users/{owner}/repos?{query}")
        if not isinstance(items, list):
            raise RuntimeError("Respuesta inesperada; no se publica inventario parcial.")
        for r in items:
            if r.get("fork") is True and not r.get("private", True) and r["owner"]["login"].lower() == owner.lower():
                found[str(r["id"])] = {
                    "id": str(r["id"]), "name": r["name"], "full_name": r["full_name"],
                    "url": r["html_url"], "default_branch": r["default_branch"],
                    "archived": r["archived"], "visibility": "public",
                    "pushed_at": r.get("pushed_at"), "license_spdx": (r.get("license") or {}).get("spdx_id")
                }
        if len(items) < 100:
            break
        page += 1
    return found

def compare(previous, current):
    old = {str(r["id"]): r for r in previous}
    changed = []
    for k in sorted(old.keys() & current.keys()):
        differences = {f: {"before": old[k].get(f), "after": current[k].get(f)}
                       for f in ("name", "full_name", "default_branch", "archived", "visibility")
                       if old[k].get(f) != current[k].get(f)}
        if differences:
            changed.append({"id": k, "changes": differences})
    return {"new": [current[k] for k in sorted(current.keys()-old.keys())],
            "not_observed": [old[k] for k in sorted(old.keys()-current.keys())],
            "changed": changed, "observed_count": len(current)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner", default="vladimiracunadev-create")
    parser.add_argument("--upstream", action="store_true", help="Consultar parent/source y actividad por fork; requiere más solicitudes.")
    args = parser.parse_args()
    seed = json.loads((ROOT/"catalog/inventory.json").read_text())
    if args.owner.lower() != seed["owner"].lower():
        parser.error("El catálogo corresponde a otra cuenta.")
    current = list_forks(args.owner)
    if args.upstream:
        for r in current.values():
            detail = request_json("https://api.github.com/repos/" + r["full_name"])
            for field in ("parent", "source"):
                v = detail.get(field) or {}
                r[field] = {k: v.get(k) for k in ("full_name", "html_url", "archived", "pushed_at", "default_branch")} if v else None
    result = compare(seed["repositories"], current)
    result.update({"owner": args.owner, "timestamp": datetime.now(timezone.utc).isoformat(),
                   "note": "No observado no implica eliminado; comprobar permisos, visibilidad y búsqueda. Ningún catálogo fue modificado.",
                   "snapshot": list(current.values())})
    target = ROOT/"observaciones"
    target.mkdir(exist_ok=True)
    path = target/("sync-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + ".json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(f"{len(current)} observados; {len(result['new'])} nuevos; {len(result['changed'])} cambios; {len(result['not_observed'])} no observados. Informe: {path.relative_to(ROOT)}")
if __name__ == "__main__":
    main()
