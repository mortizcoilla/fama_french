# Governance — Reglas SR-01..SR-07 y flujo de ciclos

## 1. Las 7 reglas de integridad de fuentes (SR)

Estas reglas son **no negociables**. Aplican a todo productor (humano o
agente) que participe del proyecto. El verificador las aplica al
cierre de cada ciclo con poder de veto.

### SR-01 — Toda cita debe estar en `sources_log.md`
Ninguna afirmación que atribuya un hallazgo, una definición, una
fórmula, un año, un journal, o un autor a una fuente externa puede
aparecer en el cuerpo de la tesis sin un ID de entrada en
`sources_log.md` con estado `VERIFICADO` o `VERIFICADO-PARCIAL`.

### SR-02 — Cita no verificable → "FUENTE NO LOCALIZADA" o exclusión
Si tras un intento razonable de verificación (apertura del DOI/URL,
búsqueda por título + autor + año, consulta al journal) la fuente no
se localiza, se anota en `sources_log.md` con estado `FUENTE NO
LOCALIZADA` y se excluye del cuerpo de la tesis. **Nunca se inventa
una referencia.**

### SR-03 — Toda afirmación cuantitativa debe tener fuente documentada
Cifras, coeficientes, p-valores, retornos, volatilidades, TER, AUM,
fechas de listado, ISIN — todo dato cuantitativo lleva, en el cuerpo
de la tesis, una nota al pie o referencia alfanumérica que apunte a la
entrada correspondiente en `sources_log.md`.

### SR-04 — DOI/URL debe abrir y mostrar el paper correcto
Para cada paper, la verificación mínima es:
- El DOI/URL abre y devuelve una página con título visible.
- El título visible coincide (o difiere en ≤ 5 palabras por
  cuestiones de formato) con el título citado.
- Los autores, año y journal coinciden con la cita.
- Se anota el método de verificación y la fecha en `sources_log.md`.

### SR-05 — Tickers/ISIN/TER de ETF deben estar confirmados en fuente primaria
Para cada ETF del universo, la verificación mínima es:
- Ticker cotiza en la bolsa declarada (BCS / NYSE / LSE / NASDAQ).
- ISIN, fecha de listado y TER provienen del emisor, del folleto
  informativo, de la ficha del fondo o de la página del proveedor
  (BlackRock, Vanguard, State Street, Itaú, BCI, etc.) o de la
  página oficial del mercado (BCS, NYSE, LSE).
- Para ETF BCS: la fuente primaria es la **CMF** (Comisión para el
  Mercado Financiero) o el emisor directamente.

### SR-06 — Bibliografía debe coincidir 1:1 con `sources_log.md` verificados
La bibliografía final de la tesis sólo incluye entradas que constan
en `sources_log.md` con estado `VERIFICADO` o `VERIFICADO-PARCIAL`.
Las entradas `FUENTE NO LOCALIZADA` se documentan en un anexo de
transparencia, no en la bibliografía principal.

### SR-07 — Si falta verificación, NO se publica
Si al cierre de un ciclo el verificador detecta una violación de
SR-01 a SR-06, veta el ciclo. El productor corrige, vuelve a
verificar, y vuelve a entregar. El ciclo no se acepta hasta que el
verificador dé el visto bueno explícito.

---

## 2. Flujo de un ciclo

```
INICIO ciclo N
  │
  ├── 1. Productor trabaja en artefactos del ciclo
  │     (chapters/, sources_log.md, etf_universe.md, etc.)
  │
  ├── 2. Productor actualiza sources_log.md con cada nueva cita
  │     (ID, título, autores, año, journal, DOI/URL, estado, método, fecha)
  │
  ├── 3. Productor entrega cycle_N_summary.md listando artefactos
  │     y declarando cumplimiento de SR-01..SR-07
  │
  ├── 4. Verificador revisa:
  │     - ¿Cada cita en el cuerpo está en sources_log.md?
  │     - ¿Cada entrada verificada tiene DOI/URL y método?
  │     - ¿Cada ticker/ISIN/TER tiene fuente primaria?
  │     - ¿La bibliografía coincide con sources_log.md?
  │     - ¿Hay datos cuantitativos sin fuente?
  │     → Emite cycle_N_verifier_report.md con:
  │         · APROBADO  (siguiente ciclo)
  │         · VETADO    (productor corrige y reentrega)
  │
  └── 5. Si APROBADO → INICIO ciclo N+1
      Si VETADO     → corrección + re-verificación (cuenta como mismo ciclo)
```

## 3. Estados de una entrada en `sources_log.md`

| Estado | Significado |
|--------|-------------|
| `PENDIENTE` | Recién creada, aún no se ha intentado verificar |
| `VERIFICADO` | DOI/URL abierto, título/autores/año/journal confirmados |
| `VERIFICADO-PARCIAL` | Sólo se confirmó el abstract; el cuerpo no se leyó (admisible para SR-04 con disclaimer) |
| `FUENTE NO LOCALIZADA` | Tras 2+ intentos, no se localizó; se excluye |
| `REEMPLAZADO` | Se sustituyó por una fuente mejor; se conserva por trazabilidad |

## 4. Cómputo de progreso del verificador

El verificador, en su reporte, calcula:
- **% cobertura SR-01** = citas en cuerpo con entrada en sources_log / total de citas en cuerpo.
- **% cobertura SR-04** = papers con DOI/URL abierto y coincidencia de título / total de papers citados.
- **% cobertura SR-05** = ETF con fuente primaria confirmada / total de ETF del universo.
- **Violaciones SR-06** = entradas en bibliografía sin entrada en sources_log, o viceversa.
- **Violaciones SR-07** = claims cuantitativos sin fuente (debe ser 0).

El ciclo se aprueba sólo si todos los % son 100% y las violaciones son 0.

## 5. Quién es el verificador

En este proyecto, el verificador es el **agente `verifier`** del
runtime Mavis. Su output vive en
`working/cycles/cycle_N/cycle_N_verifier_report.md`.

El usuario (Miguel) puede vetar adicionalmente cualquier decisión del
verificador. El verificador no puede vetar al usuario.

## 6. Conflictos de política

Si el usuario pide saltarse una regla SR (ej.: "cita esto aunque no
estés seguro de la fuente"), el productor registra la excepción en
`sources_log.md` con estado `EXCEPCIÓN-USUARIO` y la justificación.
La cita igualmente se excluye de la bibliografía principal, a menos
que el usuario la reclame explícitamente como nota personal en el
anexo de transparencia.
