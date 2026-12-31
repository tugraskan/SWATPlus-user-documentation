# Nutrient Lag in Surface Runoff and Lateral Flow

In large subbasins with a time of concentration greater than 1 day, only a portion of the surface runoff and lateral flow will reach the main channel on the day it is generated. SWAT+ incorporates a storage feature to lag a portion of the surface runoff and lateral flow release to the main channel. Nutrients in the surface runoff and lateral flow are lagged as well.

Once the nutrient load in surface runoff and lateral flow is determined, the amount of nutrients released to the main channel is calculated. For nitrate in surface runoff:

$$\text{NO3}_{\text{surf}} = \left(\text{NO3}'_{\text{surf}} + \text{NO3}_{\text{surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.1}$$

where:

* $\text{NO3}_{\text{surf}}$ is the amount of nitrate discharged to the main channel in surface runoff on a given day (kg N/ha),
* $\text{NO3}'_{\text{surf}}$ is the amount of surface runoff nitrate generated in the HRU on a given day (kg N/ha),
* $\text{NO3}_{\text{surstor},i-1}$ is the surface runoff nitrate stored or lagged from the previous day (kg N/ha),
* $surlag$ is the surface runoff lag coefficient, and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

For nitrate in lateral flow:

$$\text{NO3}_{\text{lat}} = \left(\text{NO3}'_{\text{lat}} + \text{NO3}_{\text{latstor},i-1}\right)\left(1 - \exp\!\left[\frac{-1}{TT_{\text{lag}}}\right]\right) \qquad \text{4:2.5.2}$$

where:

* $\text{NO3}_{\text{lat}}$ is the amount of nitrate discharged to the main channel in lateral flow on a given day (kg N/ha),
* $\text{NO3}'_{\text{lat}}$ is the amount of lateral flow nitrate generated in the HRU on a given day (kg N/ha),
* $\text{NO3}_{\text{latstor},i-1}$ is the lateral flow nitrate stored or lagged from the previous day (kg N/ha), and
* $TT_{\text{lag}}$ is the lateral flow travel time (days).

For organic nitrogen:

$$orgN_{\text{surf}} = \left(orgN'_{\text{surf}} + orgN_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.3}$$

where:

* $orgN_{\text{surf}}$ is the amount of organic nitrogen discharged to the main channel in surface runoff on a given day (kg N/ha),
* $orgN'_{\text{surf}}$ is the amount of organic nitrogen generated in the HRU on a given day (kg N/ha),
* $orgN_{\text{stor},i-1}$ is the organic nitrogen stored or lagged from the previous day (kg N/ha),
* $surlag$ is the surface runoff lag coefficient, and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

For solution phosphorus:

$$P_{\text{surf}} = \left(P'_{\text{surf}} + P_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.4}$$

where:

* $P_{\text{surf}}$ is the amount of solution phosphorus discharged to the main channel in surface runoff on a given day (kg P/ha),
* $P'_{\text{surf}}$ is the amount of solution phosphorus generated in the HRU on a given day (kg P/ha),
* $P_{\text{stor},i-1}$ is the solution phosphorus stored or lagged from the previous day (kg P/ha),
* $surlag$ is the surface runoff lag coefficient, and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

For phosphorus attached to sediment:

$$sedP_{\text{surf}} = \left(sedP'_{\text{surf}} + sedP_{\text{stor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:2.5.5}$$

where:

* $sedP_{\text{surf}}$ is the amount of sediment-attached phosphorus discharged to the main channel in surface runoff on a given day (kg P/ha),
* $sedP'_{\text{surf}}$ is the amount of sediment-attached phosphorus generated in the HRU on a given day (kg P/ha),
* $sedP_{\text{stor},i-1}$ is the sediment-attached phosphorus stored or lagged from the previous day (kg P/ha),
* $surlag$ is the surface runoff lag coefficient, and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

The last term in each equation is the fraction of the stored amount released on any one day. It is the same fraction used for the water, described on the [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) and [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md) pages. Nitrate in tile flow is lagged in the same way, with the fraction used for tile flow.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Lag of nutrients in surface runoff | 4:2.5.1, 4:2.5.3–4:2.5.5 | Direct; see known implementation issues below. |
| Lag of nitrate in lateral flow | 4:2.5.2 | Direct. |

The surface runoff release fraction `brt` is [calculated at startup](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L70-L75) for each HRU. Each day, the nutrient loads are added to storage:

[`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L130-L135)

```fortran
      surf_bs(3,j) = Max(1.e-9, surf_bs(3,j) + sedorgn(j))
      surf_bs(4,j) = Max(1.e-9, surf_bs(4,j) + sedorgp(j))
      surf_bs(5,j) = Max(1.e-9, surf_bs(5,j) + surqno3(j))
      surf_bs(6,j) = Max(1.e-9, surf_bs(6,j) + surqsolp(j))
      surf_bs(7,j) = Max(1.e-9, surf_bs(7,j) + sedminpa(j))
      surf_bs(8,j) = Max(1.e-9, surf_bs(8,j) + sedminps(j))
```

The fraction is then released, and the released amounts are [subtracted from storage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L261-L266):

[`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L196-L201)

```fortran
      sedorgn(j) = surf_bs(3,j) * brt(j)
      sedorgp(j) = surf_bs(4,j) * brt(j)
      surqno3(j) = surf_bs(5,j) * brt(j)
      surqsolp(j) = surf_bs(6,j) * brt(j)
      sedminpa(j) = surf_bs(7,j) * brt(j)
      sedminps(j) = surf_bs(8,j) * brt(j)
```

Nutrients are subtracted from storage only once, so they do not have the loss described on the [Sediment Lag](../sediment/sediment-lag-in-surface-runoff.md) page.

Nitrate in lateral flow and tile flow is lagged together with the water:

[`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L61-L64)

```fortran
      latq(j) = bss(1,j) * hru(j)%hyd%lat_ttime
      latno3(j) = bss(2,j) * hru(j)%hyd%lat_ttime
      qtile = bss(3,j) * hru(j)%lumv%tile_ttime
      tileno3(j) = bss(4,j) * hru(j)%lumv%tile_ttime
```

Soluble phosphorus in tile flow is not lagged. Filter strips and other conservation practices are applied after the lag.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\text{NO3}_{\text{surf}}$, $\text{NO3}'_{\text{surf}}$ | `surqno3(j)` after and before release | Calculated from the equation above; generated load from [Nitrate Movement](nitrate-movement.md) |
| $\text{NO3}_{\text{lat}}$, $\text{NO3}'_{\text{lat}}$ | `latno3(j)` after and before release | Calculated from the equation above; generated load from [Nitrate Movement](nitrate-movement.md) |
| $orgN_{\text{surf}}$, $orgN'_{\text{surf}}$ | `sedorgn(j)` after and before release | Calculated from the equation above; generated load from [Organic N in Surface Runoff](organic-n-in-surface-runoff/README.md) |
| $P_{\text{surf}}$, $P'_{\text{surf}}$ | `surqsolp(j)` after and before release | Calculated from the equation above; generated load from [Soluble Phosphorus Movement](soluble-phosphorus-movement.md) |
| $sedP_{\text{surf}}$, $sedP'_{\text{surf}}$ | `sedorgp(j)`, `sedminpa(j)`, and `sedminps(j)` after and before release | Calculated from the equation above; generated load from [Organic & Mineral P](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md) |
| $\text{NO3}_{\text{surstor},i-1}$, $orgN_{\text{stor},i-1}$, $P_{\text{stor},i-1}$ | `surf_bs(5,j)`, `surf_bs(3,j)`, `surf_bs(6,j)` | Carried over from the previous day |
| $sedP_{\text{stor},i-1}$ | `surf_bs(4,j)`, `surf_bs(7,j)`, and `surf_bs(8,j)` | Carried over from the previous day |
| $\text{NO3}_{\text{latstor},i-1}$ | `bss(2,j)` | Carried over from the previous day |
| $surlag$ | `bsn_prm%surlag` | Input: [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` |
| $t_{\text{conc}}$ | `tconc(j)` | Calculated at startup; see [Time of Concentration](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.1-time-of-concentration/README.md) |
| $TT_{\text{lag}}$ | [Converted at startup](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L130-L145) to the release fraction `hru(j)%hyd%lat_ttime` | Input: [lat\_time](../../../introduction-1/hydrology/hydrology.hyd/lat_time.md) in `hydrology.hyd`; a value of zero is replaced with a [calculated travel time](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Sub-daily runs release nutrients too slowly:** with a sub-daily time step, the release fraction is [reduced to fit one time step](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L70-L72). Nutrients are [released only once a day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L196-L201) with that reduced fraction. For example, with hourly time steps, a time of concentration of 10 hours, and the default lag coefficient of 4, only 33 percent of the stored nutrients leave each day. Nothing is lost, but the loads arrive too late. With the Green & Ampt option, surface runoff is [released in every time step](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L53-L68), so the nutrients also fall behind the water. The sand, silt, clay, and aggregate loads are affected in the same way (from source reading).
* **Tile nitrate can stay in storage permanently:** if the drain [lag time](../../../introduction-1/structural-practices/tiledrain.str/lag.md) is 0.01 hours or less, the release fraction is [set to zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L148-L152) instead of one, so tile flow and its nitrate are never released (from source reading).

</details>

### Changes from SWAT 2009

* Nitrate in tile flow is lagged separately, with its own release fraction.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.5, Eqs. 4:2.5.1–4:2.5.5, pp. 275–276. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=300)
