# Pesticide Lag in Surface Runoff and Lateral Flow

In large subbasins or HRUs with a time of concentration greater than one day, only a portion of the surface runoff and lateral flow reaches the main channel on the day it is generated. In the legacy SWAT formulation (Neitsch et al., 2011), surface runoff soluble pesticide, lateral flow soluble pesticide, and sorbed pesticide attached to sediment are attenuated with the same storage-and-release lag structure used for runoff water, sediment, and nutrients:

$$pst_{\text{surf}} = \left(pst'_{\text{surf}} + pst_{\text{surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:3.4.1}$$

where:

* $pst_{\text{surf}}$ is the soluble pesticide load in surface runoff discharged to the channel on day $i$ (kg pst/ha),
* $pst'_{\text{surf}}$ is the soluble pesticide load mobilized in surface runoff on day $i$ (kg pst/ha),
* $pst_{\text{surstor},i-1}$ is the soluble pesticide stored in surface lag from day $i - 1$ (kg pst/ha),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the HRU time of concentration (hr).

Lateral flow soluble pesticide release in the legacy formulation is:

$$pst_{\text{lat}} = \left(pst'_{\text{lat}} + pst_{\text{latstor},i-1}\right)\left(1 - \exp\!\left[\frac{-1}{TT_{\text{lat}}}\right]\right) \qquad \text{4:3.4.2}$$

where:

* $pst_{\text{lat}}$ is the soluble pesticide load in lateral flow discharged to the channel on day $i$ (kg pst/ha),
* $pst'_{\text{lat}}$ is the soluble pesticide load mobilized in lateral flow on day $i$ (kg pst/ha),
* $pst_{\text{latstor},i-1}$ is the soluble pesticide stored in lateral flow lag from day $i - 1$ (kg pst/ha), and
* $TT_{\text{lat}}$ is the lateral flow travel time (days).

Sorbed pesticide attached to sediment is released using the surface runoff lag factor:

$$pst_{\text{sed}} = \left(pst'_{\text{sed}} + pst_{\text{sedstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:3.4.3}$$

where:

* $pst_{\text{sed}}$ is the sorbed pesticide load discharged to the channel on day $i$ (kg pst/ha),
* $pst'_{\text{sed}}$ is the sorbed pesticide load detached in the HRU on day $i$ (kg pst/ha),
* $pst_{\text{sedstor},i-1}$ is the sorbed pesticide stored in surface lag from day $i - 1$ (kg pst/ha),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the HRU time of concentration (hr).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface, lateral, and sorbed pesticide lag | 4:3.4.1–4:3.4.3 | Unimplemented in SWAT+. `stor_surfstor` and `swr_substor` import `output_ls_pesticide_module` without buffering `hpestb_d%pest`; [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L91-L93) exports unlagged loads directly. |

In the current source code, Equations 4:3.4.1–4:3.4.3 are not executed: while [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L81) and [`swr_substor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_substor.f90#L40) import `output_ls_pesticide_module` (and header comments in `swr_substor` mention `lat_pst`), by source reading neither routine reads, buffers, or lags any pesticide array. Instead, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L91-L93) writes unlagged daily `hpestb_d(j)%pest(ipest)%surq` and `%sed` loads (multiplied by `cnv_kg = hru(j)%area_ha` to kg pst) directly to surface hydrograph slot `3`:

[`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L91-L93)

```fortran
      do ipest = 1, cs_db%num_pests
        obcs(icmd)%hd(3)%pest(ipest) = (hpestb_d(j)%pest(ipest)%surq + hpestb_d(j)%pest(ipest)%sed) * cnv_kg
      end do
```

Similarly, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L172-L175) sums unlagged surface (`3`), lateral (`4`), and tile (`5`) pesticide loads directly into total HRU outflow:

[`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L172-L175)

```fortran
      do ipest = 1, cs_db%num_pests
        obcs(icmd)%hd(1)%pest(ipest) = obcs(icmd)%hd(3)%pest(ipest) + obcs(icmd)%hd(4)%pest(ipest) +    &
                                                                      obcs(icmd)%hd(5)%pest(ipest)
      end do
```

See [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) and [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md) for the active `stor_surfstor` and `swr_substor` routines that lag runoff water, sediment, and nutrients.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{surf}}$, $pst'_{\text{surf}}$ | `hpestb_d(j)%pest(ipest)%surq` (unlagged) | Computed in `pest_lch`; exported via `obcs(icmd)%hd(3)%pest` in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L92) (kg pst/ha) |
| $pst_{\text{sed}}$, $pst'_{\text{sed}}$ | `hpestb_d(j)%pest(ipest)%sed` (unlagged) | Computed in `pest_pesty`; exported via `obcs(icmd)%hd(3)%pest` in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L92) (kg pst/ha) |
| $pst_{\text{lat}}$, $pst'_{\text{lat}}$ | `hpestb_d(j)%pest(ipest)%latq` (unlagged) | Computed in `pest_lch`; exported via `obcs(icmd)%hd(4)%pest` and summed in `hd(1)` (kg pst/ha) |
| $pst_{\text{surstor},i-1}$, $pst_{\text{latstor},i-1}$, $pst_{\text{sedstor},i-1}$ | None (unimplemented) | No pesticide lag storage array is updated in `stor_surfstor` or `swr_substor` |
| $surlag$ | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` (not applied to pesticides) |
| $t_{\text{conc}}$ | `tconc(j)` | HRU time of concentration (hr; not applied to pesticides) |
| $TT_{\text{lat}}$ | `hru(j)%hyd%lat_ttime` | [lat\_time](../../../introduction-1/hydrology/hydrology.hyd/lat_time.md) in `hydrology.hyd` (days; not applied to pesticides) |

### Changes from SWAT 2009

* Equations 4:3.4.1–4:3.4.3 preserve the legacy SWAT 2009 formulation for reference; active SWAT+ handling of pesticide outflows is documented under **Source Code Implementation**.
* Moves the lag coefficient and lateral travel-time inputs into the SWAT+ files summarized in Table 4:3-4.

Table 4:3-4: SWAT+ input variables referenced by legacy pesticide lag equations.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SURLAG` | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` |
| `LAT_TTIME` | `hru(j)%hyd%lat_ttime` | [lat\_time](../../../introduction-1/hydrology/hydrology.hyd/lat_time.md) in `hydrology.hyd` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.4, Eqs. 4:3.4.1–4:3.4.3, Table 4:3-4, pp. 287–288. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=312)
