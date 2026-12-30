# Fate and Transport of Bacterial Biomass

Respiration and mortality remove a fraction of live bacterial biomass from the biozone each day, while mortality simultaneously supplies organic residue to plaque accumulating in pore space. Daily respiration loss is proportional to live biomass:

$$
R_{\text{resp}} = \gamma B \qquad \text{(2)}
$$

where:

* $R_{\text{resp}}$ is the daily biomass loss to respiration (kg/ha),
* $\gamma$ is the respiration rate coefficient (dimensionless for a daily step), and
* $B$ is the live bacterial biomass prior to the daily update (kg/ha).

Daily mortality loss follows the same linear form:

$$
R_{\text{mort}} = \phi B \qquad \text{(3)}
$$

where:

* $R_{\text{mort}}$ is the daily biomass loss to mortality (kg/ha),
* $\phi$ is the mortality rate coefficient (dimensionless for a daily step), and
* $B$ is the live bacterial biomass prior to the daily update (kg/ha).

High pore-water velocity can detach and export biomass into the underlying subsoil. The empirical power-law sloughing rate is:

$$
R_{\text{slough}} = \eta v_{\text{p}}^{\delta} \qquad \text{(4)}
$$

where:

* $R_{\text{slough}}$ is the daily biomass sloughing loss (kg/ha),
* $\eta$ is the linear sloughing coefficient ($\text{kg/ha}$ per $(\text{mm/day})^{\delta}$),
* $v_{\text{p}}$ is the biozone pore velocity (mm/day), and
* $\delta$ is the sloughing exponent (dimensionless).

Dead biomass and retained solids from septic tank effluent build plaque, while sloughing removes plaque. Written over a daily step, the plaque mass balance is:

$$
\Delta P = R_{\text{mort}}
+ \frac{\sigma \sum_i V_{\text{eff},i} C_{\text{solids},i}}{1000 A_{\text{d}}}
- R_{\text{slough}}
\qquad \text{(5)}
$$

where:

* $\Delta P$ is the daily change in plaque mass (kg/ha),
* $R_{\text{mort}}$ is the daily mortality gain (kg/ha),
* $\sigma$ is the solids-to-plaque conversion factor (dimensionless),
* $V_{\text{eff},i}$ is the daily effluent volume from septic system $i$ ($\text{m}^3$),
* $C_{\text{solids},i}$ is the total solids concentration in effluent from system $i$ (mg/L),
* $A_{\text{d}}$ is the drainfield area (ha),
* $1000$ converts volume–concentration products ($\text{m}^3 \cdot \text{mg/L} = \text{g}$) to kilograms, and
* $R_{\text{slough}}$ is the daily sloughing loss (kg/ha).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Respiration and mortality $R_{\text{resp}}, R_{\text{mort}}$ | (2), (3) | Direct in [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L211); temperature multiplier `ctmp` is fixed at `1.` (`#L115`). |
| Sloughing $R_{\text{slough}}$ | (4) | Modified in [`sep_biozone.f90#L213-L214`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L213-L214); uses `bz_perc(j)` (mm/d) instead of pore velocity and multiplies by `biom(j)`. |
| Daily plaque balance $\Delta P$ | (5) | Modified in [`sep_biozone.f90#L217-L224`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224); uses HRU area `bza`, `tssconcs`, and zero `qstemm` inflow (suspected defect). |
| Nonnegative plaque increment | Code-only safeguard | [`sep_biozone.f90#L221`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L221) floors `rplqm` at `0.`, preventing net plaque loss outside failure reset (`#L152-L156`). |
| Temperature scaling (Jeong et al., 2011) | Not implemented | Commented out at [`sep_biozone.f90#L112-L115`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115); only the above-freezing call gate in `hru_control` is active. |

#### Loss terms and plaque accumulation

[`sep_read.f90#L42-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44) and [`septic_parm_read.f90#L44-L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L49) load structural and effluent parameters ([`septic_data_module.f90#L5-L16`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L5-L16)). After [`swr_percmain.f90#L86-L133`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L133) routes soil water (recording `bz_perc(j)` at [`swr_percmicro.f90#L98-L102`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) before mass-balance caps at [`#L109-L117`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L109-L117)), [`hru_control.f90#L414-L419`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) calls `sep_biozone`, which evaluates the three biomass loss terms:

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L214)

```fortran
    !! Respiration rate(kg/ha)  Eq. 4-2
    rrsp = ctmp * sep(isep)%rsp * biom(j)

    !! Mortality rate(kg/ha) Eq. 4-3
    rmort = ctmp * sep(isep)%mrt * biom(j)

    !! Slough-off rate(kg/ha)
    rslg = sep(isep)%slg1 * bz_perc(j) ** sep(isep)%slg2 * biom(j)
```

It then adds effluent suspended solids (`tssconcs`) and floors the daily plaque increment at zero:

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224)

```fortran
    !! Build up of plqm(kg/ha) Eq.4-5
    ! kg/ha (perday) = kg/ha + dimensionless * m^3/d * mg/l / (1000*ha)
      rplqm = (rmort - rslg) + sep(isep)%plq * qin *                    &
                       sepdb(sep(isep)%typ)%tssconcs / (1000. * bza)
    rplqm = max(0.,rplqm)

    !! Add build up to plqm  ! kg/ha = kg/ha + kg/ha
      plqm(j) = plqm(j) + rplqm
```

Two suspected defects recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md) affect these calculations: `bz_perc(j)` is never reset daily ([`zero1.f90#L46`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46)) so skipped days reuse stale percolation depths, and `qstemm` has only zero assignments ([`allocate_parms.f90#L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L51), [`zero1.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48)) so `qin` remains zero ([`sep_biozone.f90#L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L121)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Respiration and mortality coefficients $\gamma, \phi$ | `rsp`, `mrt` | Input ([resp](../../../../introduction-1/structural-practices/septic.str/resp.md), [mort](../../../../introduction-1/structural-practices/septic.str/mort.md)) |
| Sloughing parameters $\eta, \delta$ | `slg1`, `slg2` | Input ([slough1](../../../../introduction-1/structural-practices/septic.str/slough1.md), [slough2](../../../../introduction-1/structural-practices/septic.str/slough2.md)) |
| Plaque conversion and suspended solids $\sigma, C_{\text{solids},i}$ | `plq`, `tssconcs` | Input ([tds_conv](../../../../introduction-1/structural-practices/septic.str/tds_conv.md), [tss](../../../../introduction-1/databases/septic.sep/tss.md), [typ](../../../../introduction-1/structural-practices/septic.str/typ.md)) |
| Receiving area and effluent inflow $A_{\text{d}}, V_{\text{eff},i}$ | HRU area `bza`, `q_rate` (`qstemm` zero) | Input ([area](../../../../introduction-1/structural-practices/septic.str/area.md), [q_rate](../../../../introduction-1/databases/septic.sep/q_rate.md)) |
| Operation flag and start year | `opt`, `yr` | Input ([operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md)) |

### Changes from SWAT 2009

* SWAT+ uses percolation depth and live biomass in the sloughing expression, and normalizes the effluent solids contribution to plaque over HRU area using suspended solids concentration.
* SWAT+ floors the daily plaque increment at zero, whereas Eq. (5) permits negative daily plaque change when sloughing exceeds additions.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.2, Eqs. (2)–(5), pp. 396–397. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 396–397](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=423).
* Siegrist et al. (2005), Project No. WU-HT-00-27, Eqs. 4-2 through 4-5, p. 4-4 (included in the [theory references](../../../references.md)).
* Jeong et al. (2011), *Transactions of the ASABE* 54(5):1693–1704, Eqs. (1)–(3), describes the SWAT biomass and plaque balances ([PDF](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf); [theory references](../../../references.md)).
