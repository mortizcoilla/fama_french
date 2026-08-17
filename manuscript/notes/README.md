# notes/ — borradores y material auxiliar

Esta carpeta contiene material de trabajo que **no forma parte del
manuscrito final** (caps 1-10) pero se conserva para trazabilidad.

## Contenido

- `08_paso4_currency_original.md` — borrador original del addendum de
  robustez cambiaria (paso 4 del cap 8). El contenido fue integrado en
  `chapters/08_limitaciones.md` §8.4 en el ciclo 5 (v1.1, 2026-08-02).
  Se conserva aquí como snapshot de la versión antes de la integración.

## Regla de uso

El manuscrito final (`chapters/*.md`) es la única fuente para
`working_paper.html`, `notebook_reproducible.ipynb` y `anexos.zip`. Los
archivos de esta carpeta son:

- Referencia histórica (qué se pensó, qué se rechazó, qué se integró)
- Material para una versión futura del paper si la robustez cambiaria
  se expande (e.g., proxy de ECH-CLP de fuente limpia, ver §8.4
  "Próximo paso" en cap 8)

## Regla de exclusión

`13_build_anexos.py` **no** incluye esta carpeta en `anexos.zip`
(glob limitado a `chapters/*.md`). Si en el futuro se decide re-incluir
el draft en el zip de anexos, modificar el script de build.
