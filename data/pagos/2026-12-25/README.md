# Bizum y transparencia de los retiros en España

**Datos a 25 de diciembre de 2026 · Solo para mayores de 18 años · CC BY 4.0**

Entre las 35 marcas con ingresos por Bizum documentados, 25 no aclaran si se puede retirar por esa vía, nueve indican que no y una remite a transferencia. En esas mismas 35 marcas, encontramos tanto un plazo como un importe mínimo de retirada por algún método en 28 casos. **Ese plazo y ese mínimo son generales. No describen un pago por Bizum.**

| Situación de la retirada por Bizum | Muestra completa | Con ingreso por Bizum documentado |
|---|---:|---:|
| Confirmada por Bizum | 0 | 0 |
| No consta | 31 | 25 |
| No | 9 | 9 |
| Por transferencia | 1 | 1 |
| Total de marcas | 41 | 35 |

| Información localizada sobre la retirada por cualquier método | Muestra completa de retiradas | Con ingreso por Bizum documentado |
|---|---:|---:|
| Plazo y mínimo | 32 | 28 |
| Solo plazo | 8 | 5 |
| Solo mínimo | 0 | 0 |
| Ninguno | 3 | 2 |
| Total de marcas | 43 | 35 |

## Cómo comprobar los datos

1. Descarga [bizum.csv](bizum.csv), [retiradas.csv](retiradas.csv) y [reproducir.py](reproducir.py) en la misma carpeta.
2. Ejecuta `python3 reproducir.py` desde esa carpeta. Solo utiliza la biblioteca estándar. Para verificar los archivos en Linux, ejecuta `sha256sum -c SHA256SUMS`.
3. Cada fila representa una marca. La columna `fuente` enlaza a su documentación y `verificado_el` indica la fecha registrada para la marca. Las fuentes pueden variar entre tablas. Para obtener la última columna, selecciona las filas con `deposito_bizum` igual a «Sí» y cruza por `marca` sin duplicados. Para el segundo cuadro se cuentan los valores no vacíos de `plazo_publicado` y `retirada_minima_eur`.

Las verificaciones de las fichas van del 4 al 15 de diciembre. La versión descargada el día 25 incorpora aclaraciones de fuentes, incluida la de 888. La muestra de métodos exige identificar al menos un método de ingreso o retirada. Las otras dos marcas de la tabla de retiradas son Luckia y Casumo. Las tablas no son un censo. La ausencia de información en la documentación consultada deja la cuestión abierta. Los plazos pueden referirse a distintas fases del pago. No se hicieron transacciones ni se midió el tiempo de llegada del dinero.

**Fuentes actualizadas** · [Estudio sobre Bizum](https://radarbono.es/estudios/bizum/) · [Plazos y mínimos por marca](https://radarbono.es/retiradas/) · [Catálogo de datos](https://radarbono.es/datos/)

**Cita sugerida** · RadarBono (2026). *Bizum y transparencia de los retiros en España*, edición de 25 de diciembre. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Financiación y acuerdos de afiliación](https://radarbono.es/como-ganamos-dinero/). Datos para análisis, sin recomendaciones de juego.

## English summary

Among 35 brands documenting Bizum deposits in Spain, 25 left direct Bizum withdrawals unclear, nine ruled them out and one specified a bank transfer. For withdrawals in general, 28 of these 35 brands published both a timeframe and a minimum amount. The two samples overlap. Count each brand once. Terms were taken from public pages and do not measure actual settlement times.
