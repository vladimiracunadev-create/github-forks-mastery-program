<div align="center">

# Arquitectura

**GitHub Forks Mastery Program · 106 programas · 12 familias · 943 clases planificadas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![programas](https://img.shields.io/badge/programas-106-7c3aed?style=flat-square)](../catalog/README.md) [![clases](https://img.shields.io/badge/clases%20planificadas-943-1d4ed8?style=flat-square)](../catalog/README.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Catálogo](../catalog/README.md) · [🧭 Rutas](RUTAS.md) · [📖 Docs](README.md) · [📚 Glosario](GLOSARIO.md) · [❓ FAQ](PREGUNTAS-FRECUENTES.md)

</div>

---

![Arquitectura](../assets/docs/arquitectura.svg)

![Ciclo del programa](../assets/flujo-programa.svg)

```mermaid
flowchart LR
    API["API pública de GitHub"] -->|sync.py| INV["catalog/inventory.json / .csv"]
    INV --> CAT["catalog/README.md"]
    INV --> PROG["programas/ID/ README + curriculum.json"]
    PROG --> VAL["scripts/validate.py"]
    DOCS["docs/ + README"] --> CHK["scripts/check_docs.py"]
    VAL --> CI["GitHub Actions"]
    CHK --> CI
```

| Ruta | Contenido |
|---|---|
| `catalog/` | Inventario (JSON y CSV) y catálogo por familias |
| `programas/<ID>/` | Un programa por fork; el ID de repositorio es estable |
| `docs/` | Estándar, rutas, método, guías y glosario |
| `scripts/` | `validate.py`, `sync.py`, `check_docs.py` (Python estándar) |
| `tests/` | Pruebas con `unittest` |
| `.github/` | CI, plantillas de issues y PR |

Reglas clave: no mover ni renumerar clases existentes; el inventario es la fuente de verdad de las cifras; los forks nunca se modifican desde aquí.

---

<sub>Material de estudio independiente. No redistribuye código ni documentación de los forks; no certifica competencias. [Seguridad y límites](SEGURIDAD-Y-LIMITES.md) · [Metodología](METODOLOGIA.md)</sub>
