# Pesticide Application

A pesticide operation applies a specified mass of active ingredient per unit area to a hydrologic response unit (HRU). Field studies show that even under calm wind conditions, a portion of applied pesticide is lost before reaching the canopy or soil surface. The effective mass deposited equals the nominal application multiplied by the application efficiency:

$$
M_{\text{eff}} = e\,M \qquad \text{6:1.10.1}
$$

where:

* $M_{\text{eff}}$ is the effective pesticide mass reaching foliage or soil (kg pesticide/ha),
* $e$ is the application efficiency (dimensionless), and
* $M$ is the nominal pesticide application rate (kg pesticide/ha).

Plant canopy intercepts a fraction of the effective application as a function of total community leaf area index, using the complementary error function:

$$
g = \frac{1.99532 - \operatorname{erfc}(1.333\,L - 2)}{2.1} \qquad \text{6:1.10.2}
$$

where:

* $g$ is the fraction of ground covered by plant canopy (dimensionless),
* $L$ is the sum of current leaf area indices across the plant community ($\text{m}^{2}\text{/m}^{2}$), and
* $\operatorname{erfc}$ is the complementary error function (dimensionless).

Using the ground cover fraction bounded below by zero, the effective application is partitioned between plant foliage and soil:

$$
M_{\text{fol}} = g\,M_{\text{eff}} \qquad \text{6:1.10.3}
$$

where:

* $M_{\text{fol}}$ is the total pesticide deposited on foliage (kg pesticide/ha),
* $g$ is the ground cover fraction bounded below by zero (dimensionless), and
* $M_{\text{eff}}$ is the effective pesticide mass reaching foliage or soil (kg pesticide/ha).

$$
M_{\text{soil}} = (1 - g)\,M_{\text{eff}} \qquad \text{6:1.10.4}
$$

where:

* $M_{\text{soil}}$ is the total pesticide deposited on receiving soil layers (kg pesticide/ha),
* $g$ is the ground cover fraction bounded below by zero (dimensionless), and
* $M_{\text{eff}}$ is the effective pesticide mass reaching foliage or soil (kg pesticide/ha).

Foliar pesticide is distributed among plants in proportion to each plant's share of total leaf area index, and the soil fraction is split between the top two soil layers according to the application method's surface placement fraction. Precipitation can subsequently wash pesticide off foliage onto the surface soil layer, and foliar and soil residues degrade according to their respective half-lives.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Effective application | 6:1.10.1 | Direct in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L427-L431) and [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L754-L764). |
| Canopy ground cover | 6:1.10.2 | Direct with `gc < 0.` floor in [`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L36-L43). |
| Foliage deposit | 6:1.10.3 | Modified: split across community plants by `lai / lai_sum_local` when `lai_sum_local > 1.e-6` in [`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L46-L51). |
| Soil deposit | 6:1.10.4 | Modified: split between soil layers 1 and 2 via `surf_frac` in [`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L52-L54). |

#### Dispatch and partitioning

[`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L85) dispatches scheduled `pest` operations, while [`dtbl_lum_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L241-L255) and [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L754-L764) handle decision-table `pest_apply` actions (with [`mgt_read_chemapp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_chemapp.f90#L44-L47) reading application methods). Both callers multiply the entered rate by `app_eff` before calling `pest_apply`:

[`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L427-L431)

```fortran
            ipl = 1
            ipest = mgt%op1                                     !sequential pesticide type from pest community
            ipestop = mgt%op4                                   !surface application option from chem app data base
            pest_kg = mgt%op3 * chemapp_db(ipestop)%app_eff    !amount applied in kg/ha
            call pest_apply (j, ipest, pest_kg, ipestop)
```

[`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L36-L54) recomputes `lai_sum_local` from current per-plant LAI (avoiding stale `pcom%lai_sum` after earlier same-day management operations), applies Eq. 6:1.10.2 with a `0.` floor, distributes foliar deposits by LAI share, splits soil deposits between layers 1 and 2, and accumulates same-day totals (`apply_f`, `apply_s` at [`#L59-L60`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L59-L60)):

[`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L36-L54)

```fortran
      lai_sum_local = 0.
      do ipl = 1, pcom(j)%npl
        lai_sum_local = lai_sum_local + pcom(j)%plg(ipl)%lai
      end do

      !! calculate ground cover using fresh lai_sum
      gc = (1.99532 - erfc(1.333 * lai_sum_local - 2.)) / 2.1
      if (gc < 0.) gc = 0.

      !! update pesticide levels on ground and foliage
      if (lai_sum_local > 1.e-6) then
        do ipl = 1, pcom(j)%npl
          pl_frac = pcom(j)%plg(ipl)%lai / lai_sum_local
          cs_pl(j)%pl_on(ipl)%pest(ipest) = cs_pl(j)%pl_on(ipl)%pest(ipest) + gc * pl_frac * pest_kg
        end do
      end if
      surf_frac = chemapp_db(pestop)%surf_frac
      cs_soil(j)%ly(1)%pest(ipest) = cs_soil(j)%ly(1)%pest(ipest) + (1. - gc) * surf_frac * pest_kg
      cs_soil(j)%ly(2)%pest(ipest) = cs_soil(j)%ly(2)%pest(ipest) + (1. - gc) * (1. - surf_frac) * pest_kg
```

#### Post-application fate and caveats

When daily precipitation is at least `2.54` mm ([`hru_control.f90#L512`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L512)), [`pest_washp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_washp.f90#L26-L39) moves `washoff` (capped at available foliar residue) to layer 1, but overwrites `hpestb_d(j)%pest(k)%wash` across plants instead of summing (`#L36`). [`pest_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L58-L67) precomputes daily survival factors `exp_w(-.693 / hlife)` (setting `0.` for nonpositive half-lives), used in [`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_decay.f90#L47-L86) when `temp_decay /= 1`. As tracked in [Model issues](../../../../MODEL_ISSUES.md), unmatched pesticide names are not rejected (keeping a database row number in `mgt_sched` or `0` in `actions`), and calibrating foliar/soil half-lives does not recompute precomputed `decay_f`/`decay_s` when `temp_decay /= 1`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $M_{\text{eff}}$ | `pest_kg` | Computed in [`mgt_sched.f90#L430`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L430) / [`actions.f90#L763`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L763) |
| $e$ | `chemapp_db(ipestop)%app_eff` | [app_eff](../../../introduction-1/management-practices/chem_app.ops/app_eff.md) in `chem_app.ops` |
| $M$ | `mgt%op3` or `d_tbl%act(iac)%const` | Schedule `op_data3` or decision-table `const` |
| $g$ | `gc` (floored at `0.`) | Computed in [`pest_apply.f90#L42-L43`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_apply.f90#L42-L43) |
| $L$ | `lai_sum_local` | Sum of `pcom(j)%plg(ipl)%lai` across community |
| $M_{\text{fol}}$ | `gc * pl_frac * pest_kg` summed across plants | Added to `cs_pl(j)%pl_on(ipl)%pest(ipest)` (split by `lai / lai_sum_local`) |
| $M_{\text{soil}}$ | `(1. - gc) * pest_kg` | Split between `ly(1)` and `ly(2)` by [surf_frac](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) |

### Changes from SWAT 2009

* Moves pesticide application efficiency from the pesticide database into the chemical application method file and adds a soil placement fraction splitting soil deposits between layers 1 and 2.
* Distributes intercepted foliar pesticide across multiple species in the HRU plant community by each plant's share of current leaf area index.
* Floors the canopy cover fraction at zero and guards against division by a near-zero community leaf area index.

Table 6:1-10: SWAT 2009 pesticide application variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-10 image).

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC` (`.mgt`) | `mon`/`day` or `hu_sch` | `management.sch` (`mgt_operatn`) |
| `MGT_OP = 4` (`.mgt`) | `op_typ = pest` (or `pest_apply` action) | `management.sch` or `lum.dtl` |
| `PEST_ID` (`.mgt`) | `op_data1` (or `option`) | Matched to `constituents.cs` pesticide list |
| `PST_KG` (`.mgt`) | `op_data3` (or `const`) | `management.sch` or `lum.dtl` |
| `AP_EF` (`pest.dat`) | `chemapp_db%app_eff` | [app_eff](../../../introduction-1/management-practices/chem_app.ops/app_eff.md) in `chem_app.ops` |

### Related literature

* Leonard, R. A., W. G. Knisel, and D. A. Still. (1987). GLEAMS: Groundwater loading effects of agricultural management systems. *Transactions of the ASAE*, 30(5), 1403–1418.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.10, Eqs. 6:1.10.1–6:1.10.4, Table 6:1-10, p. 370. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=397)
