# Bacteria Lag in Surface Runoff

In large subbasins or HRUs with a time of concentration greater than one day, only a portion of surface runoff reaches the main channel on the day it is generated. In the legacy SWAT formulation (Neitsch et al., 2011), soluble and sediment-attached less-persistent and persistent bacteria in surface runoff are lagged daily by:

$$bact_{\text{lp,surf}} = \left(bact'_{\text{lp,surf}} + bact_{\text{lp,surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.1}$$

$$bact_{\text{p,surf}} = \left(bact'_{\text{p,surf}} + bact_{\text{p,surstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.2}$$

$$bact_{\text{lp,sed}} = \left(bact'_{\text{lp,sed}} + bact_{\text{lp,sedstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.3}$$

$$bact_{\text{p,sed}} = \left(bact'_{\text{p,sed}} + bact_{\text{p,sedstor},i-1}\right)\left(1 - \exp\!\left[\frac{-surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:4.3.4}$$

where:

- $bact_{\text{lp,surf}}$ and $bact_{\text{p,surf}}$ are soluble less-persistent and persistent bacteria discharged to the channel on day $i$ ($\text{\# cfu/m}^{2}$),
- $bact_{\text{lp,sed}}$ and $bact_{\text{p,sed}}$ are sediment-attached less-persistent and persistent bacteria discharged to the channel on day $i$ ($\text{\# cfu/m}^{2}$),
- primed quantities denote loads generated in the HRU on day $i$, and subscript $i-1$ denotes surface lag storage remaining from the previous day ($\text{\# cfu/m}^{2}$),
- $surlag$ is the surface runoff lag coefficient, and $t_{\text{conc}}$ is the HRU time of concentration ($\text{hr}$).

In SWAT+, Equations 4:4.3.1–4:4.3.4 are **not implemented**: surface runoff storage buffers water, sediment, and nutrients without updating bacteria lag storage, and HRU hydrograph generation resets pathogen outflow slots to zero.

### Source Code Implementation

**Classification: Unimplemented in source (unused `surf_bs(9:12,:)` slots in `stor_surfstor`; `hru_hyds` zeros pathogen hydrographs).**

Header documentation in [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L63-L70) still describes surface lag slots `surf_bs(9:12,:)` for persistent and less-persistent bacteria, yet by source reading no executable lines in `stor_surfstor` read, accumulate, or release any bacteria or pathogen array:

```fortran
!!    surf_bs(9,:)  |# colonies/ha|amount of less persistent bacteria in
!!                                |solution lagged over one day
!!    surf_bs(10,:) |# colonies/ha|amount of persistent bacteria in
!!                                |solution lagged over one day
!!    surf_bs(11,:) |# colonies/ha|amount of less persistent bacteria
!!                                |sorbed lagged over one day
!!    surf_bs(12,:) |# colonies/ha|amount of persistent bacteria
!!                                |sorbed lagged over one day
```

Moreover, during HRU hydrograph assembly, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L94-L96) sets surface pathogen hydrograph outputs directly to zero:

```fortran
      do ipath = 1, cs_db%num_paths
        obcs(icmd)%hd(3)%path(ipath) = 0
      end do
```

See [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) for the active `brt(j)` release calculation in `stor_surfstor`.

Table 4:4-3: SWAT+ variables and parameters related to bacteria surface lag.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $surlag$ | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` (not applied to pathogens) |
| Legacy bacteria lag slots | `surf_bs(9:12,:)` | Header-only slots in `stor_surfstor`; no executable lag calculation |
| Surface pathogen hydrograph load | `obcs(icmd)%hd(3)%path(ipath)` | Assigned `0` daily in `hru_hyds` |

### Related literature

Surface runoff bacteria lag Equations 4:4.3.1–4:4.3.4 were formulated for SWAT 2009 (Neitsch et al., 2011).

### Changes from SWAT 2009

SWAT+ removes surface bacteria lag calculations from `stor_surfstor` (retaining only legacy header comments for `surf_bs(9:12,:)`) and zeros HRU surface pathogen hydrograph loads in `hru_hyds`.
