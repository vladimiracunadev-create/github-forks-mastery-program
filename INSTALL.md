<div align="center">

# Instalación

**GitHub Forks Mastery Program · 106 programas · 12 familias · 943 clases planificadas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![programas](https://img.shields.io/badge/programas-106-7c3aed?style=flat-square)](catalog/README.md) [![clases](https://img.shields.io/badge/clases%20planificadas-943-1d4ed8?style=flat-square)](catalog/README.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Catálogo](catalog/README.md) · [🧭 Rutas](docs/RUTAS.md) · [📖 Docs](docs/README.md) · [📚 Glosario](docs/GLOSARIO.md) · [❓ FAQ](docs/PREGUNTAS-FRECUENTES.md)

</div>

---

![Instalación](assets/docs/instalar.svg)

## Requisitos

| Recurso | Mínimo |
|---|---|
| Sistema | Windows, macOS o Linux/ChromeOS |
| Python | 3.10 o superior, sin dependencias externas |
| RAM / CPU / GPU | 512 MB · cualquiera · no se usa |
| Almacenamiento | Menos de 10 MB |

No se clonan ni ejecutan los forks; el estudio de cada fork se hace en laboratorios aislados con datos ficticios.

## Validar

```bash
python3 scripts/validate.py
python3 scripts/check_docs.py
python3 -m unittest discover -s tests
```

Con uv: `uv run --no-project python scripts/validate.py`.

## Sincronizar el inventario

```bash
python3 scripts/sync.py --owner vladimiracunadev-create
```

Consulta solo la API pública de GitHub y deja un informe local en `observaciones/` (ignorado por Git). Si necesitas autenticar, define `GITHUB_TOKEN` en el entorno; nunca lo guardes en archivos.

---

<sub>Material de estudio independiente. No redistribuye código ni documentación de los forks; no certifica competencias. [Seguridad y límites](docs/SEGURIDAD-Y-LIMITES.md) · [Metodología](docs/METODOLOGIA.md)</sub>
