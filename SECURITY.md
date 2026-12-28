<div align="center">

# Seguridad del repositorio

**GitHub Forks Mastery Program · 106 programas · 12 familias · 943 clases planificadas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![programas](https://img.shields.io/badge/programas-106-7c3aed?style=flat-square)](catalog/README.md) [![clases](https://img.shields.io/badge/clases%20planificadas-943-1d4ed8?style=flat-square)](catalog/README.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Catálogo](catalog/README.md) · [🧭 Rutas](docs/RUTAS.md) · [📖 Docs](docs/README.md) · [📚 Glosario](docs/GLOSARIO.md) · [❓ FAQ](docs/PREGUNTAS-FRECUENTES.md)

</div>

---

![Seguridad del repositorio](assets/docs/seguridad.svg)

## Qué reportar

- Vulnerabilidades en `scripts/` o en los flujos de CI.
- Credenciales, tokens o datos personales publicados por error.
- Contenido que facilite daño o uso ofensivo no autorizado.

## Cómo

Usa *Security → Report a vulnerability* en GitHub. No abras un issue público con datos sensibles.

## Alcance

Es un repositorio de contenido estático: no opera servicios ni recoge datos. `scripts/sync.py` consulta solo la API pública de GitHub y escribe un informe local; **no clona ni ejecuta forks**. Las vulnerabilidades de cada fork o upstream se reportan a sus mantenedores, no aquí.

## Versiones atendidas

Solo la rama `main` más reciente. No hay plazos de respuesta garantizados.

Ver también [seguridad y límites](docs/SEGURIDAD-Y-LIMITES.md).

---

<sub>Material de estudio independiente. No redistribuye código ni documentación de los forks; no certifica competencias. [Seguridad y límites](docs/SEGURIDAD-Y-LIMITES.md) · [Metodología](docs/METODOLOGIA.md)</sub>
