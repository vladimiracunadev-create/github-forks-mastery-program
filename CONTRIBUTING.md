<div align="center">

# Guía de contribución

**GitHub Forks Mastery Program · 106 programas · 12 familias · 943 clases planificadas**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![programas](https://img.shields.io/badge/programas-106-7c3aed?style=flat-square)](catalog/README.md) [![clases](https://img.shields.io/badge/clases%20planificadas-943-1d4ed8?style=flat-square)](catalog/README.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Catálogo](catalog/README.md) · [🧭 Rutas](docs/RUTAS.md) · [📖 Docs](docs/README.md) · [📚 Glosario](docs/GLOSARIO.md) · [❓ FAQ](docs/PREGUNTAS-FRECUENTES.md)

</div>

---

![Guía de contribución](assets/docs/contribuir.svg)

## Qué se necesita más

1. Verificar upstream, commit, licencia y fecha de cada fork (hoy `pendiente`).
2. Redactar clases originales en español siguiendo el [estándar pedagógico](docs/ESTANDAR-PEDAGOGICO.md).
3. Probar ejemplos en laboratorios aislados y registrar la evidencia.
4. Corregir enlaces, glosario y rutas.

## Flujo

1. Abre un issue describiendo el cambio.
2. Trabaja en una tanda pequeña: un programa o un bloque.
3. Respeta las [reglas permanentes](AGENTS.md): no renumerar ni mover clases existentes, ID de repositorio estable.
4. Valida antes de enviar:

```bash
python3 scripts/validate.py
python3 scripts/check_docs.py
python3 -m unittest discover -s tests
```

5. Envía un pull request con la fuente que respalda cada afirmación.

## Cómo se registra un avance

Los estados válidos son `planificado`, `investigado`, `redactado`, `probado`, `validado` y `desactualizado`. Para pasar de uno al siguiente hace falta evidencia; un ejemplo no ejecutado se marca como *no probado*. Ver [metodología](docs/METODOLOGIA.md).

## No se aceptan

- Copias de README, manuales, código, modelos, ROM, datasets o assets de terceros.
- Capacidades atribuidas a un fork sin verificar.
- Instaladores o automatizaciones de terceros sin revisión, o datos personales reales.
- Instrucciones ofensivas fuera de entornos propios y autorizados.

Al participar aceptas el [código de conducta](CODE_OF_CONDUCT.md) y publicas tu aporte bajo las [licencias](LICENSE-CONTENT.md) del proyecto.

---

<sub>Material de estudio independiente. No redistribuye código ni documentación de los forks; no certifica competencias. [Seguridad y límites](docs/SEGURIDAD-Y-LIMITES.md) · [Metodología](docs/METODOLOGIA.md)</sub>
