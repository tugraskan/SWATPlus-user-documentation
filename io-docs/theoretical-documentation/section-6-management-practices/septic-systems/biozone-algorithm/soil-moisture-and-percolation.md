# Soil Moisture and Percolation

Suspended solids and dead biomass accumulate as plaque in the biozone. As plaque fills pore space, saturated water storage decreases:

$$
\theta_{s} = \theta_{si} - \frac{M_{\text{plaque}}}{\rho_{\text{bio}}} \qquad \text{(8)}
$$

where:

* $\theta_{s}$ is the saturated water depth with plaque present (mm),
* $\theta_{si}$ is the initial saturated water depth without plaque (mm),
* $M_{\text{plaque}}$ is the accumulated plaque mass per unit area ($\text{kg/m}^2$), and
* $\rho_{\text{bio}}$ is the biomass bulk density ($\text{kg/m}^3$), with the quotient converted from meters to millimeters.

The daily biozone water balance adds septic tank effluent and deducts percolation, evapotranspiration, and lateral flow:

$$
\theta^{t} = \theta^{t-1} + \frac{Q_{\text{STE}}}{10 A_{d}} - I_{p} - ET - Q_{\text{lat}} \qquad \text{(9)}
$$

where:

* $\theta^{t}$ and $\theta^{t-1}$ are biozone water depths at the end and start of day $t$ (mm),
* $Q_{\text{STE}}$ is the daily septic tank effluent volume ($\text{m}^3$),
* $A_{d}$ is the drainfield area (ha; 1 mm over 1 ha equals $10\,\text{m}^3$),
* $I_{p}$ is percolation leaving the biozone (mm/day),
* $ET$ is evapotranspiration from the biozone (mm/day), and
* $Q_{\text{lat}}$ is lateral drainage from the biozone (mm/day).

Percolation to the underlying subsoil is triggered when biozone moisture exceeds field capacity. Effective biozone hydraulic conductivity defines the daily upper limit on percolation:

$$
I_{\text{pot}} = K_{\text{bz}} \Delta t \qquad \text{(10)}
$$

where:

* $I_{\text{pot}}$ is the conductivity-limited potential percolation depth (mm),
* $K_{\text{bz}}$ is the effective biozone hydraulic conductivity (mm/h; see [Clogging Effect on Hydraulic Conductivity](clogging-effect-on-hydraulic-conductivity.md)), and
* $\Delta t$ is the routing time step (24 h for daily simulation).

The travel time required to drain pore space between saturation and field capacity is:

$$
TT_{\text{perc}} = \frac{\theta_{s} - \theta_{f}}{K_{\text{bz}}}
$$

where:

* $TT_{\text{perc}}$ is the percolation travel time (h),
* $\theta_{s}$ is the biozone saturated water depth (mm),
* $\theta_{f}$ is the biozone field capacity (mm), and
* $K_{\text{bz}}$ is the effective biozone hydraulic conductivity (mm/h).

Following SWAT storage routing (Neitsch et al., 2005), drainage release above field capacity is:

$$
I_{\text{excess}} =
\begin{cases}
(\theta - \theta_{f})\left[1 - \exp\!\left(-\Delta t / TT_{\text{perc}}\right)\right], & \theta > \theta_{f} \\
0, & \theta \le \theta_{f}
\end{cases}
\qquad \text{(11)}
$$

where:

* $I_{\text{excess}}$ is the depth released by storage routing over the time step (mm),
* $\theta$ is the biozone water depth prior to drainage (mm),
* $\theta_{f}$ is the biozone field capacity (mm),
* $\Delta t$ is the time step (h), and
* $TT_{\text{perc}}$ is the percolation travel time (h).

Actual percolation is the smaller of the conductivity limit and the storage-routing release:

$$
I_{p} = \min\!\left(I_{\text{pot}},\, I_{\text{excess}}\right) \qquad \text{(12)}
$$

where:

* $I_{p}$ is the actual daily percolation leaving the biozone (mm),
* $I_{\text{pot}}$ is the conductivity-limited potential percolation (mm), and
* $I_{\text{excess}}$ is the storage-routing release (mm).

When saturation capacity drops to field capacity, gravity drainage ceases and continued inflow can saturate overlying layers and cause surface ponding.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Saturated storage with plaque $\theta_{s}$ | (8) | Modified in [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199); uses `por * thk` (omitting wilting point) minus `plqm / (bd * 10.)`. |
| Daily biozone water balance $\theta^{t}$ | (9) | Modified in [`swr_percmain.f90#L86-L133`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L133) and [`sep_biozone.f90#L117-L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L125); `qstemm` remains zero (suspected defect). |
| Conductivity limit $I_{\text{pot}}$ | (10) | Direct in [`swr_percmicro.f90#L98-L102`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) (`sol_k_sep * 24.`). |
| Travel time and storage routing $TT_{\text{perc}}, I_{\text{excess}}$ | (11) | Modified in [`swr_percmicro.f90#L75-L96`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L96); active `hk` subtracts `fc` (mm) from `hk` (h) before flooring at `2.` h. |
| Actual percolation $I_{p}$ | (12) | Direct in [`swr_percmicro.f90#L95-L102`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L95-L102) prior to mass-balance adjustments (`#L109-L117`). |
| Dedicated septic surface overflow | Not implemented | General saturation excess runs in [`swr_satexcess.f90#L42-L92`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L42-L92); `qsrf` is zeroed at [`sep_biozone.f90#L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L110). |
| Bounds and failing-system travel time | Code-only safeguard | Conductivity floor/cap (`#L82-L83`), `2.` h `hk` floor (`#L92`), `1.e10` h failing `hk` (`#L87`), and `sw_excess > 1.e-5` mm gate ([`swr_percmain.f90#L111`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L111)). |

#### Effluent inflow, routing, and plaque-adjusted saturation

[`allocate_parms.f90#L49-L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L49-L57) and [`zero1.f90#L46-L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51) initialize `qstemm`, `bz_perc`, and `sep_tsincefail` to zero:

[`zero1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51)

```fortran
      bz_perc = 0.
      plqm = 0.
      qstemm = 0
      i_sep = 0
      sep_opt= 1
      sep_tsincefail = 0
```

During daily simulation, soil-water routing executes in [`swr_percmain.f90#L86-L136`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L136) before `sep_biozone` runs ([`hru_control.f90#L414-L419`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419)). When layer temperature exceeds `0 °C` ([`swr_percmicro.f90#L55-L58`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L55-L58)) and `sw_excess > 1.e-5` mm, [`swr_percmicro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L92-L102) routes drainage and saves `bz_perc(j)` before later mass-balance caps (`#L109-L117`):

[`swr_percmicro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L92-L102)

```fortran
      soil(j)%phys(ly1)%hk = Max(2., soil(j)%phys(ly1)%hk)

      !! compute seepage to the next layer
      sepday = (soil(j)%phys(ly1)%st - soil(j)%phys(ly1)%fc) * (1. - Exp(-24. / soil(j)%phys(ly1)%hk))
      sepday = Max(0., sepday)

      !! limit maximum seepage from biozone layer below potential perc amount
      if(ly1 == i_sep(j).and.sep(isep)%opt ==1) then
        sepday = min(sepday,sol_k_sep *24.)
        bz_perc(j) = sepday
      end if
```

Inside the active biozone step, [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199) updates saturated storage from porosity, thickness, and plaque mass (kg/ha):

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199)

```fortran
    !! Saturated water content in the biozone - Eq. 4-7
    ! mm = mm - kg/ha / (kg/m^3 * 10)
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%por *                &
                          sep(isep)%thk-plqm(j) /(sep(isep)%bd*10.)
```

For hydraulic failure and recovery logic ([`sep_biozone.f90#L132-L160`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160), [`#L201-L204`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204)), see [Simulating Active and Failing Systems](../integration-of-biozone-algorithm/simulating-active-and-failing-systems.md). Suspected defects affecting this page—zero `qstemm`, `hk` unit mismatch, stale `bz_perc`, `por * thk` baseline omitting wilting point, and unseeded `sep_tsincefail`—are recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Biozone placement depth and thickness | `dp_bioz`, `thk_bioz` (mm) | Input ([dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md)) |
| Biomass density and field-capacity parameters | `bm_dens`, `fc_lin`, `fc_exp` | Input ([bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md), [fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md)) |
| Soil saturated hydraulic conductivity | `soil(j)%phys(bz_lyr)%k` (mm/h) | Input ([soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)) |
| Operation flag, start year, and recovery duration | `opt`, `yr`, `t_fail` (days) | Input ([operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md), [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md)) |
| Per-capita effluent rate | `q_rate` (unread; `0.227` m³/person/day in [Osu_1hru](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.sep#L2-L4)) | Input ([q_rate](../../../../introduction-1/databases/septic.sep/q_rate.md)) |

### Changes from SWAT 2009

* SWAT+ retains Eqs. (8)–(12) for plaque-adjusted saturation, conductivity-limited percolation, and exponential storage routing within the HRU soil-water loop.
* SWAT+ adds a 2 h minimum travel time, a $10^{10}$ h failing-system travel time, and a `1.e-5` mm drainable-water threshold, while routing excess saturated soil water through the general saturation-excess routine.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.5, Eqs. (8)–(12), pp. 398–399. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 398–399](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=425).
* Neitsch et al. (2005), Section 2:3.2, pp. 146–147, presents the exponential storage-routing formulation underlying Eq. (11) (included in the [theory references](../../../references.md)). [SWAT 2005 Theory](https://swat.tamu.edu/media/1292/SWAT2005theory.pdf#page=164).
