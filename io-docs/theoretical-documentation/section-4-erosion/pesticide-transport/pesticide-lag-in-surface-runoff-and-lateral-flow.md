# Pesticide Lag in Surface Runoff and Lateral Flow

In large subbasins or HRUs with a time of concentration greater than one day, surface runoff and subsurface lateral flow can be attenuated using daily lag storage equations. In the legacy SWAT formulation (Neitsch et al., 2011), surface runoff soluble pesticide, lateral flow soluble pesticide, and sorbed pesticide attached to sediment are released according to:

$$pst_{\text{surf}} = \left(pst'_{\text{surf}} + pst_{\text{surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:3.4.1}$$

$$pst_{\text{lat}} = \left(pst'_{\text{lat}} + pst_{\text{latstor},i-1}\right)\left(1 - \exp\!\left[\frac{-1}{TT_{\text{lat}}}\right]\right) \qquad \text{4:3.4.2}$$

$$pst_{\text{sed}} = \left(pst'_{\text{sed}} + pst_{\text{sedstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:3.4.3}$$

where:

- $pst_{\text{surf}}$, $pst_{\text{lat}}$, and $pst_{\text{sed}}$ are the soluble surface, soluble lateral, and sorbed pesticide loads discharged to the channel on day $i$ ($\text{kg pst/ha}$),
- $pst'_{\text{surf}}$, $pst'_{\text{lat}}$, and $pst'_{\text{sed}}$ are the pesticide loads mobilized in the HRU on day $i$ ($\text{kg pst/ha}$),
- $pst_{\text{surstor},i-1}$, $pst_{\text{latstor},i-1}$, and $pst_{\text{sedstor},i-1}$ are the amounts stored in lag from day $i - 1$ ($\text{kg pst/ha}$),
- $surlag$ is the surface runoff lag coefficient, $t_{\text{conc}}$ is the HRU time of concentration ($\text{hr}$), and $TT_{\text{lat}}$ is the lateral flow travel time ($\text{days}$).

In SWAT+, Equations 4:3.4.1–4:3.4.3 are **not implemented**: daily surface, sorbed, lateral, and tile pesticide loads computed by the soil transport routines are delivered directly to HRU hydrograph outputs without surface or subsurface lag buffering.

### Source Code Implementation

**Classification: Unimplemented in source (legacy lag equations absent; unlagged delivery in `hru_hyds`).**

While [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L81) and `swr_substor` still import `output_ls_pesticide_module` (and header comments in `swr_substor` mention `lat_pst`), by source reading neither routine reads, buffers, or lags any pesticide array. Instead, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L91-L93) writes the unlagged daily `hpestb_d(j)%pest(ipest)%surq` and `%sed` loads directly to the surface hydrograph channel:

```fortran
      do ipest = 1, cs_db%num_pests
        obcs(icmd)%hd(3)%pest(ipest) = (hpestb_d(j)%pest(ipest)%surq + hpestb_d(j)%pest(ipest)%sed) * cnv_kg
      end do
```

Similarly, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L172-L175) sums unlagged surface (`3`), lateral (`4`), and tile (`5`) pesticide loads directly into total HRU outflow:

```fortran
      do ipest = 1, cs_db%num_pests
        obcs(icmd)%hd(1)%pest(ipest) = obcs(icmd)%hd(3)%pest(ipest) + obcs(icmd)%hd(4)%pest(ipest) +    &
                                                                      obcs(icmd)%hd(5)%pest(ipest)
      end do
```

See [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) and [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md) for the active `stor_surfstor` and `swr_substor` routines that lag runoff water, sediment, and nutrients.

Table 4:3-4: SWAT+ variables and parameters related to pesticide lag.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $surlag$ | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` (not applied to pesticides) |
| $TT_{\text{lat}}$ (days) | `hru(j)%hyd%lat_ttime` | [lat\_time](../../../introduction-1/hydrology/hydrology.hyd/lat_time.md) in `hydrology.hyd` (not applied to pesticides) |
| Surface + sorbed hydrograph load (kg) | `obcs(icmd)%hd(3)%pest(ipest)` | Unlagged sum from `hpestb_d(j)%pest(ipest)%surq + %sed` in `hru_hyds` |
| Total HRU hydrograph load (kg) | `obcs(icmd)%hd(1)%pest(ipest)` | Sum of unlagged surface (`3`), lateral (`4`), and tile (`5`) hydrograph slots in `hru_hyds` |

### Related literature

Surface and subsurface pesticide lag Equations 4:3.4.1–4:3.4.3 were documented for SWAT 2009 (Neitsch et al., 2011).

### Changes from SWAT 2009

SWAT+ omits surface and lateral/tile pesticide lag buffering (`stor_surfstor` and `swr_substor` lag water, sediment, and nutrients, while `hru_hyds` transfers unlagged daily `hpestb_d%pest` loads directly into HRU hydrograph outflows).
