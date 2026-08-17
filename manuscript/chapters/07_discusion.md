# Capítulo 7 — Discusión

> **Señalización del capítulo.**
> **Pregunta:** ¿cómo se interpreta el diferencial de betas hallado en el
> capítulo 6 — es una ineficiencia de la plaza BCS o un efecto de medición?
> **Respuesta (adelantada):** es ante todo un efecto de moneda. Convertido
> el mismo subyacente a la misma divisa, la beta del IT NOW IPSA en USD
> (1,040) es estadísticamente indistinguible de la del ECH en NYSE (0,993):
> **el factor que divide a Chile es primero el peso, y después la
> microestructura local**. **Por qué importa:** cambia la recomendación
> práctica — la decisión entre BCS y NYSE/LSE no es una decisión sobre
> "calidad de la plaza", sino una decisión explícita sobre exposición
> cambiaria al CLP.

## 7.1 Lo que confirman los resultados y lo que no

Los resultados corregidos del capítulo 6 (cycle 7) entregan un panorama
matizado sobre la aplicabilidad de los modelos factoriales de Fama-French a
la población de ETF latinoamericanos y emergentes. Un hallazgo resiste todos
los contrastes con solidez (H1 en Mkt-RF); dos quedan en zona indeterminada
(H2 no concluyente, H3 sugerente); y un resultado que versiones anteriores
reportaban como rechazo — el GRS — se revierte una vez corregida la
convención del estadístico.

**H1 (confirmada en Mkt-RF; reinterpretada por la descomposición).** La
mayor exposición al factor Mkt-RF de los ETF NYSE/LSE respecto a los BCS
(β media 0,995 vs 0,238; diferencia 0,756; t=5,75; p=0,0008) es la
confirmación más robusta de la tesis: sobrevive la corrección de Holm por
testeo múltiple y el bootstrap de bloques (IC 95% [0,582; 0,874]). El signo
y la magnitud son consistentes con la intuición: los ETF internacionales
siguen benchmarks amplios (S&P Latin America 40, MSCI EM) cuya correlación
con el portafolio agregado de emergentes es alta por construcción, mientras
que los ETF BCS siguen subyacentes Chile-específicos (S&P/CLX IPSA) cuya
correlación con EM es menor.

La contribución nueva del cycle 7 es la **descomposición del diferencial**.
Al convertir los retornos BCS a USD con la fórmula correcta
($1+r_{USD}=(1+r_{CLP})/(1+r_{USDCLP})$), la beta del IT NOW IPSA en USD
sube a 1,040, prácticamente idéntica a la del ECH-USD (0,993): **el mismo
subyacente, en la misma moneda, tiene la misma beta sin importar la plaza**.
La descomposición del gap de 0,756 atribuye en promedio +0,472 (≈62%) al
componente de denominación — el retorno del peso chileno descorrelaciona al
ETF BCS del factor EM medido en USD — y el residual ≈0,28 (≈38%) a
microestructura local (precios NAV casi estables en algunos ETF BCS,
retornos cero frecuentes). La corrección de Dimson por thin trading apunta
en la misma dirección: la beta del BCS-12 sube de 0,604 a 0,982 al incluir
rezagos del factor, nivelándose con ECH-USD. La lectura correcta de H1 ya
no es "los ETF BCS están menos expuestos al mercado", sino **"el factor que
divide a Chile es primero el peso, y después la microestructura local"**.

La refutación de H1 en SMB (los BCS tienen SMB positivo +0,20, los NYSE/LSE
−0,10; p=0,0135, no sobrevive Holm) es inesperada. La explicación más
plausible es de composición: los ETF BCS Chile-pesados cargan papeles de
mediana capitalización del IPSA, mientras que los ETF NYSE/LSE sobre LatAm
están dominados por megacaps (Vale, Petrobras, Itaú) que saturan el factor
large-cap. En HML la diferencia es marginal (p=0,0607).

**H2 (no concluyente).** Versiones anteriores reportaban una "refutación en
dirección opuesta": alpha FF5F promedio BCS de +4,11% anual vs −1,68% en
NYSE/LSE (p=0,051). Ese número era en gran parte un **artefacto de tasa
libre de riesgo**: descontar la RF en USD a retornos en CLP incorpora el
diferencial de tasas CLP-USD (~2-3% anual) como si fuera alpha. Con la RF
correcta por jurisdicción (TPM del BCCh para BCS), el alpha BCS baja a
+1,57% anual, la diferencia contra NYSE/LSE (−1,68%) pierde significancia
(t=−1,32; p=0,226), y el IC bootstrap 95% de la diferencia [−2,09; 7,64]
incluye holgadamente el cero. La H2 no se confirma ni se refuta: la muestra
no tiene potencia suficiente para distinguir un mirage de un alpha genuino
del orden de 1-2% anual. La narrativa del "mirage invertido" se retira; lo
que queda es una pregunta abierta que requiere más ETF BCS smart beta o
series más largas.

**H3 (sugerente, no concluyente).** La H3 formulada como "momentum no es
estadísticamente significativo en LATAM" muestra evidencia en contra, pero
más débil de lo reportado antes: media de los t-stats de β_Mom en los 9 ETF
LATAM = −0,905, p=0,0103. El test no sobrevive la corrección de Holm (el
umbral correspondiente es 0,0100 y falla por 0,0003), la evidencia
posicional es débil (7 de 9 ETF con t<0; binomial p=0,1797) y el bootstrap
de bloques entrega IC 95% [−2,125; 0,547], que toca el cero. Al expandir a
los 19 ETF la señal se diluye (p=0,1364). El patrón apunta a anti-momentum
o reversal de corto plazo — consistente con Cakici-Tang-Yan (2016) [FF-033]
y con la microestructura ilíquida de la plaza — pero la evidencia es
**sugerente, no concluyente**. La implicación práctica (no implementar
estrategias momentum Long/Short en ETF LatAm) se mantiene como
recomendación prudencial, no como resultado estadístico duro.

**GRS (no rechaza).** El resultado que versiones anteriores reportaban como
"rechazo conjunto de los cuatro modelos" era un artefacto doble: la
covarianza de residuos con divisor incorrecto y la RF inconsistente. Con la
convención estándar (divisor $T-K-1$, $\Omega$ sin constante) y RF
coherente, el GRS **no rechaza ningún modelo** sobre los 19 ETF (F/p: CAPM
0,53/0,926; FF3F 0,72/0,765; Carhart 0,88/0,606; FF5F 0,92/0,573), ni en
los sub-universos BCS, NYSE/LSE, Chile-pesado, smart beta o LATAM broad
(`data/processed/grs_subuniverses.csv`). La conclusión correcta es la
opuesta a la anterior: **los modelos factoriales EM sí capturan
conjointamente los alphas de los ETF de la muestra**, y los alphas
individuales significativos son la excepción, no la regla.

## 7.2 Implicaciones para la práctica de inversión en Chile

**Inversionista retail con horizonte largo.** El par ECH-CLP (BCS) y
ECH-USD (NYSE) replica el mismo subyacente MSCI Chile IMI 25/50. Una vez
corregido el thin trading (Dimson: β BCS-12 = 0,982) y la denominación
(β USD-equiv ≈ 1,0 en ambos), la exposición al mercado es esencialmente la
misma; lo que cambia entre plazas es el riesgo cambiario y la liquidez, no
la beta. Para un inversionista sin cobertura cambiaria, el listing en BCS
protege contra caídas del peso; para uno con cobertura implícita
(exportador, AFP), el listing en NYSE ofrece mayor liquidez y spreads más
acotados.

**Inversionista con mandato multifactor.** La no-rechazo del GRS cambia la
recomendación anterior: los factores EM **sí bastan** para explicar la
cross-section de estos ETF como conjunto. Un portafolio multifactor
construido con los factores EM Mkt-RF/SMB/HML no deja alphas conjuntos por
explicar; la construcción puede basarse en exposiciones factoriales
directas sin necesidad de stock-picking residual por ETF.

**Inversionista con sesgo LatAm regional.** La H1 confirmada implica que un
portafolio con ETF NYSE/LSE (ILF, EWZ, LTAM) tiene mayor exposición
agregada al mercado EM que uno con ETF BCS. Pero la descomposición advierte
que buena parte de esa diferencia es exposición implícita al peso chileno:
comprar BCS no es "salirse de EM", es quedarse en EM con un overlay de
moneda local.

## 7.3 Implicaciones para la teoría de asset pricing en EM

**Sobre FF5F en EM.** La no-rechazo del GRS para los cuatro modelos, con
R² crecientes de CAPM (~0,15-0,66) a FF5F (~0,21-0,71), es consistente con
Fama-French (2017) [FF-031]: la expansión a cinco factores mejora el ajuste
sin que el modelo quede rechazado en EM. Los factores RMW y CMA, con
cobertura más corta, agregan poder explicativo modesto en esta muestra.

**Sobre smart beta en mercados ilíquidos.** La H2 queda no concluyente, por
lo que la tesis ya no puede ofrecerse como "test de esquina" del mecanismo
de Huang-Song-Xiang (2024) [FF-010]. Lo que sí aporta es una lección de
medición: en mercados con diferencial de tasas amplio, cualquier test de
alpha trans-jurisdiccional que no homogenice la RF confunde política
monetaria con performance. Esta es una advertencia metodológica reutilizable
para toda la literatura de ETF en EM con listings en moneda local.

**Sobre momentum en LatAm.** La evidencia de anti-momentum (media t=−0,905)
es sugerente pero no sobrevive los controles de testeo múltiple ni el
bootstrap. La lectura honesta es que momentum en ETF LatAm no exhibe la
prima positiva de Jegadeesh-Titman y que el signo negativo es consistente
con reversal de corto plazo en mercados ilíquidos [FF-033], pero el
resultado requiere confirmación con más activos o frecuencia semanal.

## 7.4 Reflexión metodológica

El cycle 7 de correcciones es, en sí mismo, una contribución metodológica
de la tesis. Cuatro lecciones:

1. **La RF es parte del modelo, no un detalle operativo.** El error de
   descontar RF-USD a retornos CLP inflaba los alphas BCS en ~2,5 puntos
   porcentuales anuales y generó una conclusión falsa (H2 "refutada en
   dirección opuesta") que sobrevivió seis ciclos de revisión.

2. **La conversión cambiaria es una fórmula, no una aproximación.** El
   error de signo en la conversión CLP→USD (sumar el retorno del tipo de
   cambio en lugar de dividir por él) invertía la conclusión del test
   cambiario. La fórmula correcta mostró que el diferencial de betas es
   mayoritariamente denominación, no exposición real.

3. **Los estadísticos de referencia tienen convenciones exactas.** El GRS
   con divisor incorrecto inflaba el F en ~3,5 veces y producía "rechazos"
   espurios. La validación contra datos sintéticos con resultado conocido
   es un paso barato que debió estar desde el ciclo 1.

4. **El testeo múltiple cambia conclusiones.** Tres hipótesis evaluadas en
   varios factores y sub-universos sin corrección producen falsos positivos
   por construcción. La corrección de Holm degradó H3 de "rechazo al 1%" a
   "sugerente", y H2 de "marginal" a "no concluyente". Reportar el p-valor
   crudo junto al ajustado, como en la Tabla 6.6, es la práctica que la
   tesis adopta en adelante.

## 7.5 Síntesis

Los resultados corregidos de la tesis son coherentes con la literatura de
EM y aportan dos contribuciones originales: (a) la **cuantificación y
descomposición del diferencial jurisdiccional BCS vs NYSE/LSE** — 62%
denominación cambiaria, 38% microestructura local — que reinterpreta la H1
como un fenómeno de moneda antes que de exposición factorial; y (b) una
**advertencia metodológica documentada** sobre tres errores de
implementación (RF, conversión cambiaria, convención GRS) que son fáciles
de cometer y difíciles de detectar en estudios trans-jurisdiccionales. Las
hipótesis H2 y H3 quedan deliberadamente abiertas: la muestra no alcanza
para resolverlas, y decirlo es parte del resultado.

## 7.6 Notas de capítulo

- **Citas:** [FF-006, FF-010, FF-031, FF-033]
- **Coherencia con cap 6:** todos los resultados referenciados se derivan
  de las Tablas 6.1 a 6.7 y de `data/processed/` (cycle 7).
- **Historial:** versiones anteriores de este capítulo reportaban H2
  "refutada en dirección opuesta", H3 "rechazada al 1%" y GRS con rechazo
  conjunto; los tres resultados se revirtieron en el cycle 7. El detalle de
  los cambios está en `reviews/cycle_7_corrections.md`.
- **Coherencia con cap 8:** las limitaciones metodológicas discutidas aquí
  son la base del cap 8 sobre limitaciones y extensiones futuras.
