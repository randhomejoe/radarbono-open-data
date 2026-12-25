---
license: cc-by-4.0
language:
- es
- en
pretty_name: "RadarBono Open Data: slot RTP by casino and Bonus Index (Spain)"
tags:
- gambling
- casino
- slots
- rtp
- bonus
- spain
- dgoj
- consumer-protection
- open-data
size_categories:
- n<1K
configs:
- config_name: rtp_por_casino
  data_files: data/rtp-por-casino.csv
  default: true
- config_name: indice_bonos_serie
  data_files: data/indice-bonos/serie.csv
- config_name: indice_bonos_2026_12
  data_files: data/indice-bonos/2026-12/indice-bonos-2026-12.csv
---

# RadarBono Open Data: slot RTP by casino and Bonus Index (Spain, DGOJ-licensed operators)

**Source / Fuente: [RadarBono (radarbono.es)](https://radarbono.es/)** · Version 1.0.0 · Released 2026-12-12 · Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

> **18+ only.** Informational data for research, journalism and consumer protection. This is **not** a recommendation to gamble.
> Gambling can be addictive – help in Spain: [www.juegoseguro.es](https://www.juegoseguro.es/). Only operators licensed by Spain's
> gambling regulator (DGOJ, Dirección General de Ordenación del Juego) are covered.

Open datasets published by RadarBono, an independent Spanish comparison site that checks the bonuses and game data of DGOJ-licensed
casinos and sportsbooks against their **official public pages**, with the date of each check. The same files are published on the
website; this repository is a versioned, citable mirror (GitHub, Zenodo DOI, Kaggle, Hugging Face).

| Dataset | File | Rows | Web page |
|---|---|---|---|
| Slot RTP by casino in Spain (RTP de tragaperras por casino en España) | `data/rtp-por-casino.csv` | 526 | [https://radarbono.es/juegos/rtp-por-casino/](https://radarbono.es/juegos/rtp-por-casino/) |
| RadarBono Bonus Index – monthly series (Índice RadarBono de bonos) | `data/indice-bonos/serie.csv`, `serie.json` | 1 month(s) | [https://radarbono.es/estudios/indice-bonos/](https://radarbono.es/estudios/indice-bonos/) |
| RadarBono Bonus Index – bonuses in the 2026-12 edition | `data/indice-bonos/2026-12/indice-bonos-2026-12.csv`, `.json` | 105 | [https://radarbono.es/estudios/indice-bonos/2026-12/](https://radarbono.es/estudios/indice-bonos/2026-12/) |

## Payment research supplement · 25 December 2026

[Bizum and withdrawal disclosures in Spain / Bizum y transparencia de los retiros](data/pagos/2026-12-25/) includes two frozen CSV files and code to reproduce the counts. The [Bizum study](https://radarbono.es/estudios/bizum/) covers 41 brands and the [withdrawal table](https://radarbono.es/retiradas/) covers 43. The samples overlap. This supplement is separate from the original v1.0.0 release.

## 1. Slot RTP by casino in Spain (`data/rtp-por-casino.csv`)

For each slot / casino game, the RTP (return to player) that each DGOJ-licensed casino **shows on the public page of the game on its
official website**, compared with the **highest RTP version published by the game provider** on its official game page.
Many providers certify several versions of the same game (e.g. 96.50 %, 95.50 %, 94.50 %) and the casino chooses which one to offer.

Snapshot: 526 casino × game checks, 15 casinos, 66 games, 12 providers, checked between 2026-12-02 and 2026-12-12.
Status counts: 143 at the provider maximum, 301 reduced, 59 without a provider reference, 23 above the published maximum (doubtful).

| Column | Meaning |
|---|---|
| `juego` | Game name |
| `proveedor` | Game provider (studio) |
| `rtp_maximo_proveedor` | Highest RTP (%) published by the provider on its official game page; empty if the provider does not publish it |
| `casino` | Casino brand (DGOJ-licensed) |
| `rtp_en_ficha_del_casino` | RTP (%) shown for the game on the casino's public game page |
| `origen_rtp` | `ficha_publica` = visible on the public game page; `codigo_fuente_ficha_publica` = not shown as text but present in the source code / game data loaded by that same public page (marked with an asterisk * on the website). 76 rows |
| `diferencia_pp` | Casino RTP minus provider maximum, in percentage points |
| `estado` | `rtp_maximo` (within ±0.1 pp = rounding), `rtp_reducido` (more than 0.1 pp below), `superior_al_publicado` (above the published maximum: doubtful value), `sin_dato_del_proveedor` |
| `categoria` | Colour category on the website: `verde_maximo`, `naranja_reducido_hasta_2pp`, `rojo_reducido_mas_de_2pp`, `gris_sin_referencia_o_dudoso` |
| `url_ficha_casino` | Public game page on the casino's official .es website (plain URL, no tracking) |
| `fecha_comprobacion` | Date (YYYY-MM-DD) the casino page was checked |
| `url_ficha_proveedor` | Provider's official game page used as reference |

**Method.** Only public pages, without logging in, without proxies, caches or mirrors and without bypassing geo-blocking. If the same
page shows several different RTP values, no value is recorded. Casinos whose site cannot be read this way have no RTP in the file.
Values are re-checked monthly. Full method: [https://radarbono.es/juegos/rtp-por-casino/](https://radarbono.es/juegos/rtp-por-casino/).

## 2. RadarBono Bonus Index (`data/indice-bonos/`)

A monthly study of the wagering requirements (rollover) and deadlines of welcome bonuses offered by DGOJ-licensed operators. Each
edition is a frozen snapshot of the bonuses verified that month; past editions are never rewritten.

Latest edition 2026-12 (data date 2026-12-03): 105 bonuses from 41 brands. Casino bonuses: mean rollover x35.3, median x35.0, 48.4 % above x35. Sports betting bonuses: median x0.0.

- `serie.csv` / `serie.json`: one row per edition – `mes`, `fecha`, `bonos`, `marcas`, mean/median rollover for casino and sports
  betting bonuses, `pct_rollover_mayor_x35`, `plazo_medio_dias`, `valor_real_medio_eur` (expected value of casino bonuses with the
  RadarBono rollover calculator at RTP 96 %), `sin_deposito`, `mejoran`, `empeoran`.
- `<YYYY-MM>/indice-bonos-<YYYY-MM>.csv|json`: every bonus in that edition – `marca`, `producto`, `descripcion`, `requisito_x`
  (rollover multiplier; 0 = no wagering), `requisito_base`, `requisito_texto`, `plazo_dias`, `plazo_texto`, `importe_max_eur`,
  `deposito_min_eur`, `sin_deposito`, `valor_real_eur`, `verificado_el`, `condiciones_oficiales`. The JSON adds the aggregates.

Method: [https://radarbono.es/estudios/indice-bonos/](https://radarbono.es/estudios/indice-bonos/).

## Sources and what is not included

- Bonus terms: official terms pages of each DGOJ-licensed operator. Licences: the public DGOJ register (ordenacionjuego.es).
  Game RTP: public game pages of casinos and official provider pages. No other affiliate sites are used as a source.
- No personal data, no user data, no affiliate/tracking links, no login-only data.
- Transparency: RadarBono is funded by affiliate commissions from some licensed operators; this does not affect the data
  (method and disclosure: https://radarbono.es/como-ganamos-dinero/).

## Update frequency

Monthly (first working days of each month), as a new release of this repository. Each release gets a new version DOI on Zenodo;
the concept DOI always resolves to the latest version. Daily updates are on the website.

## Licence and citation

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may use the data
freely, also commercially and in media, provided you credit **"RadarBono (radarbono.es)"** with a link to the page the data comes from.

Suggested citation:
> RadarBono (radarbono.es) (2026). *RadarBono Open Data: slot RTP by casino and Bonus Index (Spain, DGOJ-licensed operators)* (Version 1.0.0) [Data set]. https://radarbono.es/datos/

See `CITATION.cff` (GitHub "Cite this repository") and the Zenodo DOI badge.

## Disclaimer

Informational data only, not advice and not an invitation to gamble. Figures reflect the public pages on the date shown in each row
and may have changed since. 18+. Minors and people registered in Spain's self-exclusion register (RGIAJ) may not gamble.
Responsible gambling: [www.juegoseguro.es](https://www.juegoseguro.es/).

---

## Resumen en español

Datos abiertos de **RadarBono ([radarbono.es](https://radarbono.es/))**: (1) **RTP de tragaperras por casino en España** – el RTP que muestra cada
casino con licencia DGOJ en la ficha pública de cada juego frente al RTP máximo del proveedor, con enlace y fecha de comprobación
([https://radarbono.es/juegos/rtp-por-casino/](https://radarbono.es/juegos/rtp-por-casino/)); (2) **Índice RadarBono de bonos** – requisito de apuesta y plazos de los
bonos de bienvenida, serie mensual y bonos de cada edición ([https://radarbono.es/estudios/indice-bonos/](https://radarbono.es/estudios/indice-bonos/)). Más datos
abiertos en [https://radarbono.es/datos/](https://radarbono.es/datos/). Solo fichas y condiciones públicas oficiales, sin iniciar
sesión; el RTP tomado del código fuente de la ficha pública va marcado (`origen_rtp`). Se actualiza cada mes. Licencia CC BY 4.0:
cita «Fuente: RadarBono (radarbono.es)» con un enlace a la página del dato. Datos informativos, no una recomendación para jugar.
**Solo mayores de 18 años. La ludopatía es un riesgo del juego: [www.juegoseguro.es](https://www.juegoseguro.es/).**
