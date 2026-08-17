# H1 / H2 / H3 — Resumen de tests

Generado: 2026-08-02  |  T = 198 meses (alineados a month-end).

## H1 — Exposición Mkt-RF / SMB / HML: NYSE/LSE > BCS (FF3F)

| Factor | mean(beta BCS) | mean(beta NYSE/LSE) | diff | t-stat | p-value | MW p | H1 (5%) |
|--------|----------------|---------------------|------|--------|---------|------|---------|
| Mkt-RF | 0.233 | 0.995 | 0.761 | 5.78 | 0.001 | 0.000 | Sí |
| SMB | 0.207 | -0.098 | -0.305 | -3.09 | 0.011 | 0.007 | No |
| HML | 0.103 | 0.472 | 0.369 | 1.95 | 0.068 | 0.299 | Sí |

## H2 — Smart Beta Mirage: Jensen α (FF5F) BCS < NYSE/LSE (anualizado)

| Grupo | n | mean(α) % anual |
|-------|---|-----------------|
| BCS | 7 | 4.11 |
| NYSE/LSE | 12 | -1.68 |

t-test (Welch) NYSE/LSE vs BCS: t=-2.309, p=0.0512, decision 10%: Sí

## H3 — Momentum en LATAM (Carhart 4F): ¿es el coeficiente de Mom distinto de 0?

**LATAM (9 ETF):** n=9, t-Mom medio = -0.944, mediana = -1.094
t-test one-sample vs 0: t=-3.468, p=0.0085, sign test p=0.1797

**Todos (19 ETF):** n=19, t-Mom medio = -0.670, mediana = -1.094
t-test one-sample vs 0: t=-1.661, p=0.1140

**Lectura:** un p-value bajo lleva a rechazar H0 = 'momentum no tiene efecto'.
La **dirección** del coeficiente (signo) es la prueba de si momentum es positivo
(como en US) o negativo (anti-momentum, característico de EM per Cakici et al.).
