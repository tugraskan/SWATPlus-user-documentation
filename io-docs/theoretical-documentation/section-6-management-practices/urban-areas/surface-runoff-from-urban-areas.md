# Surface Runoff from Urban Areas

Runoff from directly connected roofs and pavement enters the storm drainage network without first crossing pervious ground, whereas runoff from disconnected impervious surfaces may flow onto soil and infiltrate. Consequently, directly connected impervious cover and the remainder of the hydrologic response unit (HRU) generate runoff along separate pathways.

### Active Runoff Partitioning

For daily simulations, potential retention and runoff depth follow the [SCS curve number procedure](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.1-runoff-volume-scs-curve-number-procedure/README.md). Directly connected impervious cover uses a curve number of 98, while the remainder of the HRU uses its moisture-adjusted curve number. The two runoff depths are weighted by their area fractions:

$$
Q_{\text{HRU}} = (1 - f_{\text{con}}) Q_{\text{rem}} + f_{\text{con}} Q_{\text{con}}
$$

where:

* $Q_{\text{HRU}}$ is the generated surface runoff depth averaged over the whole HRU (mm),
* $Q_{\text{rem}}$ is the runoff depth from the non-connected remainder of the HRU (mm),
* $Q_{\text{con}}$ is the runoff depth from directly connected impervious cover (mm), and
* $f_{\text{con}}$ is the directly connected impervious fraction of the HRU (dimensionless).

For subdaily simulations using the [Green and Ampt infiltration method](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.2-runoff-volume-green-and-ampt-infiltration-method.md), infiltration excess supplies runoff from the non-connected remainder while rainfall exceeding paved-surface initial abstraction supplies runoff from the connected fraction. The same area-weighting expression combines the two depths at each step, after which [surface runoff lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) releases a fraction of stored runoff and carries the remainder forward.

### Historical Composite Curve Number (SWAT 2009)

SWAT 2009 documented a composite curve number for the combined disconnected-impervious and pervious portion of an urban HRU (Soil Conservation Service Engineering Division, 1986; Neitsch et al., 2011, p. 384). In sequential numbering here (original SWAT 2009 equation numbers are noted in the summary table below), the disconnected impervious fraction is:

$$
f_{\text{disc}} = f_{\text{tot}} - f_{\text{con}} \qquad \text{6:3.2.1}
$$

where:

* $f_{\text{disc}}$ is the disconnected impervious fraction of the HRU (dimensionless),
* $f_{\text{tot}}$ is the total impervious fraction of the HRU (dimensionless), and
* $f_{\text{con}}$ is the directly connected impervious fraction of the HRU (dimensionless).

When total impervious cover is positive and below 30 percent, the composite curve number reduces the impervious adjustment in proportion to the disconnected share:

$$
CN_{\text{comp}} = CN_{\text{perv}} + f_{\text{tot}}(CN_{\text{imp}} - CN_{\text{perv}})\left(1 - \frac{f_{\text{disc}}}{2 f_{\text{tot}}}\right), \quad 0 < f_{\text{tot}} < 0.30 \qquad \text{6:3.2.2}
$$

where:

* $CN_{\text{comp}}$ is the composite moisture-condition-II curve number (dimensionless),
* $CN_{\text{perv}}$ is the pervious-area moisture-condition-II curve number (dimensionless),
* $CN_{\text{imp}}$ is the impervious-area moisture-condition-II curve number (dimensionless),
* $f_{\text{tot}}$ is the total impervious fraction of the HRU (dimensionless), and
* $f_{\text{disc}}$ is the disconnected impervious fraction of the HRU (dimensionless).

Above 30 percent total impervious cover, all impervious cover receives full weight:

$$
CN_{\text{comp}} = CN_{\text{perv}} + f_{\text{tot}}(CN_{\text{imp}} - CN_{\text{perv}}), \quad f_{\text{tot}} > 0.30 \qquad \text{6:3.2.3}
$$

where:

* $CN_{\text{comp}}$ is the composite moisture-condition-II curve number (dimensionless),
* $CN_{\text{perv}}$ is the pervious-area moisture-condition-II curve number (dimensionless),
* $CN_{\text{imp}}$ is the impervious-area moisture-condition-II curve number (dimensionless), and
* $f_{\text{tot}}$ is the total impervious fraction of the HRU (dimensionless).

The printed SWAT 2009 inequalities omit equality at 0.30; the underlying TR-55 procedure applies the full-weight expression at 30 percent and above.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Connected-area runoff weighting $Q_{\text{HRU}}$ | Unnumbered | Direct in [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) (daily CN) and [`sq_greenampt.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) (subdaily Green & Ampt). |
| Disconnected impervious fraction $f_{\text{disc}}$ | 6:3.2.1 (SWAT 2009: 6:3.2.3) | Not implemented; both runoff routines partition solely by `fcimp`. |
| Low-imperviousness composite CN | 6:3.2.2 (SWAT 2009: 6:3.2.1) | Not implemented; [`sq_dailycn.f90#L41-L55`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L41-L55) uses the ordinary HRU CN for the remainder. |
| High-imperviousness composite CN | 6:3.2.3 (SWAT 2009: 6:3.2.2) | Not implemented; no `fimp`-based composite CN is calculated. |
| Runoff storage and lag release | Direct | [`sq_surfst.f90#L45-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69) with `brt` initialized in [`time_conc_init.f90#L68-L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L68-L76). |
| Gates, minimum retention, and non-negativity | Code-only safeguard | `precip_eff > 0.1` mm ([`surface.f90#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L49)), `r2 >= 3.` mm ([`sq_dailycn.f90#L53`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_dailycn.f90#L53)), and `ubnrunoff >= 0.` ([`sq_greenampt.f90#L149`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L149)). |

#### Daily and subdaily generation

[`hru_control.f90#L312-L321`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L312-L321) calls `surface` for non-impounded HRUs. [`surface.f90#L45-L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L45-L57) updates the daily curve number (`cn2_init` at [`cn2_init.f90#L17-L32`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cn2_init.f90#L17-L32) and `sq_dailycn`), then dispatches `sq_daycn` or `sq_greenampt` via [`sq_volq.f90#L22-L27`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_volq.f90#L22-L27). In [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55), connected impervious runoff uses hardcoded `cnimp = 98.` (leaving `urbdb(ulu)%urbcn2` in [`urban_data_module.f90#L16`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L16) unused):

[`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55)

```fortran
      if (hru(j)%luse%urb_lu > 0) then
        surfqimp = 0.
        cnimp = 98.
        r2 = 25400. / cnimp - 254.
        bb = .2 * r2
        pb = precip_eff - bb
        if (pb > 0.) then
          surfqimp = pb * pb / (precip_eff + .8 * r2)
        end if
        ulu = hru(j)%luse%urb_lu
        surfq(j) = surfq(j) * (1. - urbdb(ulu)%fcimp) +                 &
                                          surfqimp * urbdb(ulu)%fcimp
      end if
```

Under Green & Ampt ([`sq_greenampt.f90#L92-L157`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L92-L157)), `adj_hc` is adjusted from `cnday`, infiltration excess populates `hhqday`, connected impervious runoff uses `wst(iwst)%weat%ts(k) - urb_abstinit(j)` weighted by `fcimp`, and both sum into `hhsurfq(j,k)` and `surfq(j)`. Several defects recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md) affect these paths: `sq_daycn` ignores `urbcn2`; `sq_greenampt` compares `rintns` (mm/h) against `0.017` (intended mm/min), computes `ubnrunoff` from raw station rainfall rather than effective water input, seeds `tst` without `cuminf(k-1)`, skips abstraction recovery when `precip_eff <= 0.1` mm, and carries over `swtrg` regardless of dry-day gaps; and `surface`/`sq_crackflow` ([`sq_crackflow.f90#L33-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_crackflow.f90#L33-L52)) adjust `surfq` and `hhqday` without updating `hhsurfq` routed by `sq_surfst`.

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Runoff depths $Q_{\text{HRU}}, Q_{\text{rem}}, Q_{\text{con}}$ | `surfq(j)`, `hhqday`, `surfqimp` / `ubnrunoff` | Daily `sq_daycn` or subdaily `sq_greenampt` (mm) |
| Connected impervious fraction $f_{\text{con}}$ | `urbdb(ulu)%fcimp` | Input ([frac_dc_imp](../../../introduction-1/databases/urban.urb/frac_dc_imp.md)) |
| Total & disconnected fractions $f_{\text{tot}}, f_{\text{disc}}$ | `urbdb(ulu)%fimp`; no `f_disc` runoff term | Input ([frac_imp](../../../introduction-1/databases/urban.urb/frac_imp.md)); composite CN unused |
| Curve numbers $CN_{\text{comp}}, CN_{\text{perv}}, CN_{\text{imp}}$ | `cnday(j)`, `cnimp = 98.` | Input ([cn2](../../../introduction-1/landuse-and-management/landuse.lum/cn2.md), [hyd_grp](../../../introduction-1/soils/soils.sol/hyd_grp.md)); [`urb_cn`](../../../introduction-1/databases/urban.urb/urb_cn.md) unused |
| Runoff switches, conductivity, and lag | `gampt`, `step`, `k`, `urb_init_abst`, `surq_lag` | Input ([gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md), [step](../../../introduction-1/simulation-settings/time.sim/step.md), [soil_k](../../../introduction-1/soils/soils.sol/soil_k.md), [urb_init_abst](../../../introduction-1/basin-1/parameters.bsn/urb_init_abst.md), [surq_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md)) |

### Changes from SWAT 2009

* SWAT 2009 formulated a composite curve number for combined disconnected-impervious and pervious areas using total and disconnected impervious fractions (TR-55; Eqs. 6:3.2.1–6:3.2.3).
* SWAT+ uses the ordinary HRU curve number (or Green & Ampt infiltration excess) for the non-connected remainder and blends in directly connected impervious runoff using a fixed curve number of 98 (daily) or paved-surface initial abstraction (subdaily).
* Legacy SWAT 2009 urban surface runoff inputs from Table 6:3-2 (Neitsch et al., 2011, p. 384) are preserved below for reference:

| Variable Name | Definition | File Name |
| --- | --- | --- |
| CN2 | $CN_{\text{p}}$: SCS moisture condition II curve number for pervious areas | .mgt |
| CNOP | $CN_{\text{p}}$: SCS moisture condition II curve number for pervious areas specified in plant, harvest/kill, and tillage operations | .mgt |
| URBCN2 | $CN_{\text{imp}}$: SCS moisture condition II curve number for impervious areas | urban.dat |
| FIMP | $f_{\text{tot}}$: fraction of urban land type area that is impervious | urban.dat |
| FCIMP | $f_{\text{con}}$: fraction of urban land type area that is connected impervious | urban.dat |

### Related literature

* Soil Conservation Service Engineering Division (1986), *Urban Hydrology for Small Watersheds*, Technical Release 55 (TR-55), Chapter 2 (included in the [theory references](../../references.md)).
* Neitsch et al. (2011), Section 6:3.2 and Table 6:3-2, p. 384, documents the historical TR-55 composite curve-number equations. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, p. 384](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=411).
* Green and Ampt (1911), *J. Agric. Sci.* 4(1):1–24, provides the underlying infiltration formulation (included in the [theory references](../../references.md)). [DOI](https://doi.org/10.1017/S0021859600001441).
