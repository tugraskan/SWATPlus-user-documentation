# Nutrient Lag in Surface Runoff and Lateral Flow

In large subbasins or HRUs with a time of concentration greater than one day, only a portion of surface runoff reaches the main channel on the day it is generated. Similarly, subsurface lateral flow and tile drainage experience travel-time lag through the soil profile. Nutrients transported in surface runoff and subsurface lateral or tile flow are attenuated using the same retention relationships applied to runoff water and sediment.

### Surface Runoff Nutrient Lag

Nitrate, organic nitrogen, soluble phosphorus, and sediment-attached organic, active mineral, and stable mineral phosphorus generated in surface runoff are lagged using the surface runoff release fraction:

$$\text{NO3}_{\text{surf}} = \left(\text{NO3}'_{\text{surf}} + \text{NO3}_{\text{surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.1}$$

where:

* $\text{NO3}_{\text{surf}}$ is the nitrate load discharged from the HRU in surface runoff on day $i$ (kg N/ha),
* $\text{NO3}'_{\text{surf}}$ is the nitrate mobilized in surface runoff on day $i$ (kg N/ha),
* $\text{NO3}_{\text{surstor},i-1}$ is the nitrate stored in surface lag from day $i - 1$ (kg N/ha),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

Organic nitrogen in surface runoff is lagged identically:

$$orgN_{\text{surf}} = \left(orgN'_{\text{surf}} + orgN_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.2}$$

where:

* $orgN_{\text{surf}}$ is the organic nitrogen load discharged from the HRU in surface runoff on day $i$ (kg N/ha),
* $orgN'_{\text{surf}}$ is the organic nitrogen mobilized in surface runoff on day $i$ (kg N/ha),
* $orgN_{\text{stor},i-1}$ is the organic nitrogen stored in surface lag from day $i - 1$ (kg N/ha),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

Soluble phosphorus in surface runoff is lagged using the same release fraction:

$$P_{\text{surf}} = \left(P'_{\text{surf}} + P_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.3}$$

where:

* $P_{\text{surf}}$ is the soluble phosphorus load discharged from the HRU in surface runoff on day $i$ (kg P/ha),
* $P'_{\text{surf}}$ is the soluble phosphorus mobilized in surface runoff on day $i$ (kg P/ha),
* $P_{\text{stor},i-1}$ is the soluble phosphorus stored in surface lag from day $i - 1$ (kg P/ha),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

Sediment-attached phosphorus in surface runoff is lagged similarly:

$$sedP_{\text{surf}} = \left(sedP'_{\text{surf}} + sedP_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.4}$$

where:

* $sedP_{\text{surf}}$ is the sediment-attached phosphorus load discharged from the HRU in surface runoff on day $i$ (kg P/ha),
* $sedP'_{\text{surf}}$ is the sediment-attached phosphorus mobilized in surface runoff on day $i$ (kg P/ha),
* $sedP_{\text{stor},i-1}$ is the sediment-attached phosphorus stored in surface lag from day $i - 1$ (kg P/ha),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

The same surface runoff release fraction applies equally to sediment-attached active mineral phosphorus and stable mineral phosphorus.

### Lateral Flow and Tile Nitrate Lag

Nitrate moving in lateral subsurface flow is lagged using the soil lateral flow travel time $TT_{\text{lat}}$:

$$\text{NO3}_{\text{lat}} = \left(\text{NO3}'_{\text{lat}} + \text{NO3}_{\text{latstor},i-1}\right)\left(1 - \exp\!\left[\frac{-1}{TT_{\text{lat}}}\right]\right) \qquad \text{4:2.5.5}$$

where:

* $\text{NO3}_{\text{lat}}$ is the nitrate discharged from lateral flow on day $i$ (kg N/ha),
* $\text{NO3}'_{\text{lat}}$ is the nitrate mobilized into lateral flow on day $i$ (kg N/ha),
* $\text{NO3}_{\text{latstor},i-1}$ is the nitrate stored in lateral flow lag from day $i - 1$ (kg N/ha), and
* $TT_{\text{lat}}$ is the lateral flow travel time (days).

Tile drainage nitrate is lagged independently using the tile drainage lag time (hours) with daily release fraction $1 - \exp(-24 / T_{\text{tile}})$ (see [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md)). Soluble phosphorus is not transported or lagged in lateral flow.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface runoff nutrient lag | 4:2.5.1–4:2.5.4 | Direct ([`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L130-L135), [`#L196-L201`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L196-L201), [`#L261-L266`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L261-L266)). Evaluates `surf_bs(3:8,j) * brt(j)` (extended to `sedminpa` and `sedminps`), flooring incoming storage at `1.e-9`. |
| Lateral and tile nitrate lag | 4:2.5.5 | Direct ([`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L52-L64)). Multiplies `bss(2,j)` by `lat_ttime` and `bss(4,j)` by `tile_ttime`, flooring storage and release at `1.e-6`. |

Computation of the surface runoff lag fraction `brt(j)` is documented in [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md). In [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L130-L135), daily nutrient loads are added to the HRU surface lag storage vector `surf_bs(3:8,j)` with a floor of `1.e-9`:

[`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L130-L135)

```fortran
      surf_bs(3,j) = Max(1.e-9, surf_bs(3,j) + sedorgn(j))
      surf_bs(4,j) = Max(1.e-9, surf_bs(4,j) + sedorgp(j))
      surf_bs(5,j) = Max(1.e-9, surf_bs(5,j) + surqno3(j))
      surf_bs(6,j) = Max(1.e-9, surf_bs(6,j) + surqsolp(j))
      surf_bs(7,j) = Max(1.e-9, surf_bs(7,j) + sedminpa(j))
      surf_bs(8,j) = Max(1.e-9, surf_bs(8,j) + sedminps(j))
```

In [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L196-L201), the daily released load is evaluated using `brt(j)`:

[`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L196-L201)

```fortran
      sedorgn(j) = surf_bs(3,j) * brt(j)
      sedorgp(j) = surf_bs(4,j) * brt(j)
      surqno3(j) = surf_bs(5,j) * brt(j)
      surqsolp(j) = surf_bs(6,j) * brt(j)
      sedminpa(j) = surf_bs(7,j) * brt(j)
      sedminps(j) = surf_bs(8,j) * brt(j)
```

In [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L261-L266), the released quantities are deducted from `surf_bs(3:8,j)`:

[`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L261-L266)

```fortran
      surf_bs(3,j) = surf_bs(3,j) - sedorgn(j)
      surf_bs(4,j) = surf_bs(4,j) - sedorgp(j)
      surf_bs(5,j) = surf_bs(5,j) - surqno3(j)
      surf_bs(6,j) = surf_bs(6,j) - surqsolp(j)
      surf_bs(7,j) = surf_bs(7,j) - sedminpa(j)
      surf_bs(8,j) = surf_bs(8,j) - sedminps(j)
```

Subsurface lateral flow and tile nitrate lag ([`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L52-L64), applying `hru(j)%hyd%lat_ttime` to `bss(2,j)` and `hru(j)%lumv%tile_ttime` to `bss(4,j)`) are owned by [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md). From source reading, when `ldrain > 0` and `sdr%lag <= 0.01`, [`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L148-L152) and [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L233-L237) set `tile_ttime = 0.` rather than `1.`, retaining tile flow and nitrate in `bss`; additionally, calibrating `lat_ttime` in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L112-L115) re-applies `1. - Exp(-1. / lat_ttime)` to an already converted release fraction.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\text{NO3}_{\text{surf}}$, $\text{NO3}'_{\text{surf}}$ | `surqno3(j)` after vs. before `stor_surfstor` | Released and incoming surface nitrate (kg N/ha) |
| $orgN_{\text{surf}}$, $orgN'_{\text{surf}}$ | `sedorgn(j)` after vs. before `stor_surfstor` | Released and incoming organic N (kg N/ha) |
| $P_{\text{surf}}$, $P'_{\text{surf}}$ | `surqsolp(j)` after vs. before `stor_surfstor` | Released and incoming soluble P (kg P/ha) |
| $sedP_{\text{surf}}$, $sedP'_{\text{surf}}$ | `sedorgp(j)`, `sedminpa(j)`, `sedminps(j)` after vs. before `stor_surfstor` | Released and incoming sediment-attached P (kg P/ha) |
| $\text{NO3}_{\text{surstor},i-1}$, $orgN_{\text{stor},i-1}$, $P_{\text{stor},i-1}$, $sedP_{\text{stor},i-1}$ | `surf_bs(5,j)`, `surf_bs(3,j)`, `surf_bs(6,j)`, `surf_bs(4,7,8,j)` | Surface lag storage updated in [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L130-L135) (kg/ha) |
| $surlag$ | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` (days) |
| $t_{\text{conc}}$ | `tconc(j)` (folded into `brt(j)`) | HRU time of concentration (hr); see [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) |
| $\text{NO3}_{\text{lat}}$, $\text{NO3}'_{\text{lat}}$ | `latno3(j)` after vs. before `swr_substor` (`tileno3(j)` for tile) | Released and incoming subsurface nitrate (kg N/ha) |
| $\text{NO3}_{\text{latstor},i-1}$ | `bss(2,j)` (`bss(4,j)` for tile) | Subsurface nitrate lag storage in [`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L52-L64) (kg N/ha) |
| $TT_{\text{lat}}$ | `hru(j)%hyd%lat_ttime` (pre-converted fraction; `tile_ttime` for tile) | [lat\_time](../../../introduction-1/hydrology/hydrology.hyd/lat_time.md) in `hydrology.hyd` (days) |

### Changes from SWAT 2009

* Renumbers SWAT 2009 Equations 4:2.5.1–4:2.5.5 sequentially so the four surface-runoff equations appear first (4:2.5.1–4:2.5.4) followed by lateral-flow nitrate (4:2.5.5).
* Tracks separate surface lag storage slots for sediment-attached organic, active mineral, and stable mineral phosphorus with a `1.e-9` kg/ha storage floor.
* Extends subsurface nitrate lag to tile drainage nitrate using a separate tile release fraction derived from the tile lag time in hours.
* Moves the lag inputs from legacy basin and HRU files into the SWAT+ files summarized in Table 4:2-5.

Table 4:2-5: SWAT+ input variables that pertain to nutrient lag calculations.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SURLAG` | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` |
| `LAT_TTIME` | `hru(j)%hyd%lat_ttime` | [lat\_time](../../../introduction-1/hydrology/hydrology.hyd/lat_time.md) in `hydrology.hyd` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.5, Eqs. 4:2.5.1–4:2.5.5, Table 4:2-5, pp. 275–276. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=300)
