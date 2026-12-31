# Bacteria Lag in Surface Runoff

In large subbasins or HRUs with a time of concentration greater than one day, only a portion of surface runoff reaches the main channel on the day it is generated. In the legacy SWAT formulation (Neitsch et al., 2011), soluble less-persistent and persistent bacteria in surface runoff are lagged daily by:

$$bact_{\text{lp,surf}} = \left(bact'_{\text{lp,surf}} + bact_{\text{lp,surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.1}$$

where:

* $bact_{\text{lp,surf}}$ is soluble less-persistent bacteria discharged to the channel on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact'_{\text{lp,surf}}$ is soluble less-persistent bacteria mobilized in surface runoff on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact_{\text{lp,surstor},i-1}$ is soluble less-persistent bacteria in surface lag storage from day $i - 1$ ($\text{\# cfu/m}^{2}$),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the HRU time of concentration (hr).

Soluble persistent bacteria in surface runoff follow the same lag relationship:

$$bact_{\text{p,surf}} = \left(bact'_{\text{p,surf}} + bact_{\text{p,surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.2}$$

where:

* $bact_{\text{p,surf}}$ is soluble persistent bacteria discharged to the channel on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact'_{\text{p,surf}}$ is soluble persistent bacteria mobilized in surface runoff on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact_{\text{p,surstor},i-1}$ is soluble persistent bacteria in surface lag storage from day $i - 1$ ($\text{\# cfu/m}^{2}$),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the HRU time of concentration (hr).

Sediment-attached less-persistent and persistent bacteria in surface runoff are lagged with the same release factor:

$$bact_{\text{lp,sed}} = \left(bact'_{\text{lp,sed}} + bact_{\text{lp,sedstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.3}$$

where:

* $bact_{\text{lp,sed}}$ is sediment-attached less-persistent bacteria discharged to the channel on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact'_{\text{lp,sed}}$ is sediment-attached less-persistent bacteria detached in the HRU on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact_{\text{lp,sedstor},i-1}$ is sediment-attached less-persistent bacteria in surface lag storage from day $i - 1$ ($\text{\# cfu/m}^{2}$),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the HRU time of concentration (hr).

Persistent sediment-attached bacteria follow the corresponding lag equation:

$$bact_{\text{p,sed}} = \left(bact'_{\text{p,sed}} + bact_{\text{p,sedstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.4}$$

where:

* $bact_{\text{p,sed}}$ is sediment-attached persistent bacteria discharged to the channel on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact'_{\text{p,sed}}$ is sediment-attached persistent bacteria detached in the HRU on day $i$ ($\text{\# cfu/m}^{2}$),
* $bact_{\text{p,sedstor},i-1}$ is sediment-attached persistent bacteria in surface lag storage from day $i - 1$ ($\text{\# cfu/m}^{2}$),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the HRU time of concentration (hr).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface runoff and sediment bacteria lag | 4:4.3.1–4:4.3.4 | Unimplemented in SWAT+. `stor_surfstor` retains comment-only `surf_bs(9:12,:)` slots and [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L94-L96) sets `obcs(icmd)%hd(:)%path(ipath)` to zero. |

In the current source code, Equations 4:4.3.1–4:4.3.4 are not implemented: header comments in [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L63-L70) still describe legacy bacteria surface lag slots `surf_bs(9:12,:)` (`# colonies/ha` in solution and sorbed), yet by source reading no executable lines in `stor_surfstor` read, accumulate, or release any bacteria or pathogen array. Moreover, during HRU hydrograph assembly, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L94-L96) sets surface pathogen hydrograph outputs directly to zero (and likewise zeros recharge, lateral, tile, and total pathogen hydrographs at [`#L111-L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L111-L113), [`#L129-L131`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L129-L131), [`#L146-L148`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L146-L148), and [`#L176-L178`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L176-L178)):

[`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L94-L96)

```fortran
      do ipath = 1, cs_db%num_paths
        obcs(icmd)%hd(3)%path(ipath) = 0
      end do
```

See [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) for the active `brt(j)` release calculation in `stor_surfstor`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $bact_{\text{lp,surf}}$, $bact_{\text{p,surf}}$ | `obcs(icmd)%hd(3)%path(ipath)` (zeroed) | Assigned `0` daily in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L95) (no lagged release from `hpath_bal(j)%path(ipath)%surq`) |
| $bact'_{\text{lp,surf}}$, $bact'_{\text{p,surf}}$ | `hpath_bal(j)%path(ipath)%surq` | Computed daily in `path_ls_runoff` ($\text{\# cfu/m}^{2}$; not passed to `stor_surfstor` or `hd(3)%path`) |
| $bact_{\text{lp,sed}}$, $bact_{\text{p,sed}}$ | `obcs(icmd)%hd(3)%path(ipath)` (zeroed) | Assigned `0` daily in [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L95) |
| $bact'_{\text{lp,sed}}$, $bact'_{\text{p,sed}}$ | `hpath_bal(j)%path(ipath)%sed` | Computed in `path_ls_runoff` ($\text{\# cfu/m}^{2}$; not passed to `stor_surfstor` or `hd(3)%path`) |
| $bact_{\text{lp,surstor},i-1}$, $bact_{\text{p,surstor},i-1}$, $bact_{\text{lp,sedstor},i-1}$, $bact_{\text{p,sedstor},i-1}$ | None (unimplemented) | Legacy header-only slots `surf_bs(9:12,:)` in `stor_surfstor` have no executable updates |
| $surlag$ | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` (not applied to pathogens) |
| $t_{\text{conc}}$ | `tconc(j)` | HRU time of concentration (hr; not applied to pathogens) |

### Changes from SWAT 2009

* Equations 4:4.3.1–4:4.3.4 preserve the legacy SWAT 2009 formulation for reference; active SWAT+ handling of pathogen lag storage and HRU hydrograph outputs is documented under **Source Code Implementation**.
* Moves the surface runoff lag coefficient from the legacy basin file into the SWAT+ basin parameters file (Table 4:4-3).

Table 4:4-3: SWAT+ input variables referenced by legacy bacteria lag equations.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SURLAG` | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:4.3, Eqs. 4:4.3.1–4:4.3.4, Table 4:4-3, pp. 294–295. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=319)
