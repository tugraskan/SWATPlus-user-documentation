# Nutrient Lag in Surface Runoff and Lateral Flow

In large subbasins or HRUs with a time of concentration greater than one day, only a portion of surface runoff reaches the main channel on the day it is generated. Similarly, subsurface lateral flow and tile drainage experience travel-time lag through the soil profile. Nutrients transported in surface runoff and subsurface lateral or tile flow are attenuated using the same retention relationships applied to runoff water and sediment.

## Surface Runoff Nutrient Lag

Nitrate, organic nitrogen, soluble phosphorus, and sediment-attached organic, active mineral, and stable mineral phosphorus generated in surface runoff are lagged using the surface runoff release fraction:

$$NO_{3,\text{surf}} = \left(NO'_{3,\text{surf}} + NO_{3,\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.1}$$

$$orgN_{\text{surf}} = \left(orgN'_{\text{surf}} + orgN_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.3}$$

$$P_{\text{surf}} = \left(P'_{\text{surf}} + P_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.4}$$

$$sedP_{\text{surf}} = \left(sedP'_{\text{surf}} + sedP_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.5}$$

where $NO_{3,\text{surf}}$, $orgN_{\text{surf}}$, $P_{\text{surf}}$, and $sedP_{\text{surf}}$ are the nutrient loads released to the channel on day $i$ ($\text{kg/ha}$); $NO'_{3,\text{surf}}$, $orgN'_{\text{surf}}$, $P'_{\text{surf}}$, and $sedP'_{\text{surf}}$ are the nutrients mobilized in surface runoff on day $i$ ($\text{kg/ha}$); $NO_{3,\text{stor},i-1}$, $orgN_{\text{stor},i-1}$, $P_{\text{stor},i-1}$, and $sedP_{\text{stor},i-1}$ are the amounts stored in surface lag from the previous day ($\text{kg/ha}$); $surlag$ is the surface runoff lag coefficient; and $t_{\text{conc}}$ is the time of concentration for the HRU ($\text{hr}$). The same surface runoff release fraction applies equally to sediment-attached active mineral phosphorus and stable mineral phosphorus.

## Lateral Flow and Tile Nitrate Lag

Nitrate moving in lateral subsurface flow and tile drainage is lagged using the soil lateral flow travel time $TT_{\text{lat}}$:

$$NO_{3,\text{lat}} = \left(NO'_{3,\text{lat}} + NO_{3,\text{latstor},i-1}\right)\left(1 - \exp\!\left[\frac{-1}{TT_{\text{lat}}}\right]\right) \qquad \text{4:2.5.2}$$

where $NO_{3,\text{lat}}$ is the nitrate discharged from lateral flow on day $i$ ($\text{kg N/ha}$), $NO'_{3,\text{lat}}$ is the nitrate mobilized into lateral flow on day $i$ ($\text{kg N/ha}$), $NO_{3,\text{latstor},i-1}$ is the nitrate stored in lateral flow lag from day $i - 1$ ($\text{kg N/ha}$), and $TT_{\text{lat}}$ is the lateral flow travel time ($\text{days}$). SWAT+ applies the identical lag factor $1 - \exp(-1/TT_{\text{lat}})$ to tile drainage nitrate. Soluble phosphorus is not transported or lagged in lateral flow.

### Source Code Implementation

**Classification: Direct implementation (extended to `sedminpa`/`sedminps` in `stor_surfstor` and `tileno3` in `swr_substor`).**

Computation of the surface runoff lag fraction `brt(j)` is documented in [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md). In [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L130-L135), daily nutrient loads are added to the HRU surface lag storage vector `surf_bs(3:8,j)` with a floor of `1.e-9`:

```fortran
      surf_bs(3,j) = Max(1.e-9, surf_bs(3,j) + sedorgn(j))
      surf_bs(4,j) = Max(1.e-9, surf_bs(4,j) + sedorgp(j))
      surf_bs(5,j) = Max(1.e-9, surf_bs(5,j) + surqno3(j))
      surf_bs(6,j) = Max(1.e-9, surf_bs(6,j) + surqsolp(j))
      surf_bs(7,j) = Max(1.e-9, surf_bs(7,j) + sedminpa(j))
      surf_bs(8,j) = Max(1.e-9, surf_bs(8,j) + sedminps(j))
```

In [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L196-L201), the daily released load is evaluated using `brt(j)`:

```fortran
      sedorgn(j) = surf_bs(3,j) * brt(j)
      sedorgp(j) = surf_bs(4,j) * brt(j)
      surqno3(j) = surf_bs(5,j) * brt(j)
      surqsolp(j) = surf_bs(6,j) * brt(j)
      sedminpa(j) = surf_bs(7,j) * brt(j)
      sedminps(j) = surf_bs(8,j) * brt(j)
```

In [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L261-L266), the released quantities are deducted from `surf_bs(3:8,j)`:

```fortran
      surf_bs(3,j) = surf_bs(3,j) - sedorgn(j)
      surf_bs(4,j) = surf_bs(4,j) - sedorgp(j)
      surf_bs(5,j) = surf_bs(5,j) - surqno3(j)
      surf_bs(6,j) = surf_bs(6,j) - surqsolp(j)
      surf_bs(7,j) = surf_bs(7,j) - sedminpa(j)
      surf_bs(8,j) = surf_bs(8,j) - sedminps(j)
```

Subsurface lateral flow and tile nitrate lag (Equation 4:2.5.2 for `latno3` and `tileno3`) are implemented in `swr_substor` and documented in [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md).

Table 4:2-5: SWAT+ input variables that pertain to nutrient lag.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $surlag$ | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` |
| $TT_{\text{lat}}$ (days) | `hru(j)%hyd%lat_ttime` | [lat\_time](../../../introduction-1/hydrology/hydrology.hyd/lat_time.md) in `hydrology.hyd` |
| `surf_bs(3:8,j)` ($\text{kg/ha}$) | `sedorgn`, `sedorgp`, `surqno3`, `surqsolp`, `sedminpa`, `sedminps` | Lagged in `stor_surfstor` via `brt(j)`; see [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) |
| $NO_{3,\text{lat}}$, tile nitrate ($\text{kg N/ha}$) | `latno3(j)`, `tileno3(j)` | Lagged in `swr_substor`; see [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md) |

### Related literature

Surface and subsurface nutrient lag formulations follow the SWAT 2009 travel-time attenuation approach (Neitsch et al., 2011).

### Changes from SWAT 2009

- Surface lag storage (`surf_bs`) explicitly includes separate state slots for sediment-attached organic P (`surf_bs(4,j)`), active mineral P (`surf_bs(7,j)`), and stable mineral P (`surf_bs(8,j)`), applying a minimum storage floor of `1.e-9`.
- Subsurface nitrate lag (`swr_substor`) applies Equation 4:2.5.2 to tile drainage nitrate (`tileno3`) in addition to lateral flow nitrate (`latno3`).
