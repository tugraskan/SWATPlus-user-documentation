# 2:2.3.3 Sublimation and Evaporation from the Soil

The amount of sublimation and soil evaporation will be impacted by the degree of shading. On non-ponded HRUs, the maximum amount of sublimation/soil evaporation on a given day is calculated as:

$$E_s = E'_o \cdot cov_{sol} \qquad \text{2:2.3.7}$$

where:

* $E_s$ is the maximum sublimation/soil evaporation on a given day (mm H2O),
* $E'_o$ is the potential evapotranspiration adjusted for evaporation of free water in the canopy (mm H2O), and
* $cov_{sol}$ is the soil cover index.

The soil cover index is calculated:

$$cov_{sol} = \exp(-5.0 \times 10^{-5} \cdot CV) \qquad \text{2:2.3.8}$$

where:

* $cov_{sol}$ is the soil cover index (set to 0.5 when snow water content is greater than or equal to 0.5 mm H2O), and
* $CV$ is the aboveground biomass and aboveground residue ($\text{kg ha}^{-1}$).

The maximum amount of sublimation/soil evaporation is reduced during periods of high plant water use with the relationship:

$$E'_s = \min\left[E_s, \frac{E_s \cdot E'_o}{E_s + E_t}\right] \qquad \text{2:2.3.9}$$

where:

* $E'_s$ is the maximum sublimation/soil evaporation adjusted for plant water use on a given day (mm H2O),
* $E_s$ is the maximum sublimation/soil evaporation on a given day (mm H2O),
* $E'_o$ is the potential evapotranspiration adjusted for evaporation of free water in the canopy (mm H2O), and
* $E_t$ is the maximum transpiration on a given day (mm H2O).

When $E_t$ is low, $E'_s \rightarrow E_s$. However, as $E_t$ approaches $E'_o$, $E'_s \rightarrow E_s / (1 + cov_{sol})$.

Once $E'_s$ is established, evaporative demand is satisfied sequentially from snowpack sublimation ([Section 2:2.3.3.1](2-2.3.3.1-sublimation.md)) when air temperature exceeds 0 °C, ponded wetland/paddy water ([Section 2:2.3.4](../2-2.3.4-evaporation-from-ponded-water.md)), and soil water storage ([Section 2:2.3.3.2](2-2.3.3.2-soil-water-evaporation.md)). See **Source Code Implementation** below for SWAT+ input parameter mappings, numerical bounds, and current implementation notes.

### Source Code Implementation

In [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L122-L137), SWAT+ computes `eaj` (`cov_sol`) using `hru(j)%sno_mm` (initialized from [`snow_init` in `snow.sno`](../../../../../introduction-1/hydrology/snow.sno/snow_init.md)) and `es_max`. When standing water is present on a wetland or paddy HRU (`wet(j)%flo > 0.`), [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L146) replaces `es_max` with the ponded-water evaporation equation ([Section 2:2.3.4](../2-2.3.4-evaporation-from-ponded-water.md)); otherwise (`wet(j)%flo <= 0.`), [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L150-L158) caps `es_max + ep_max` against `pet_day` and `pet` (see [Section 2:2.3.2](../2-2.3.2-transpiration.md) for the `pet_day` vs `pet` capping behavior). Remaining demand is then initialized in `esleft = es_max` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L165-L166)), passed through [sublimation](2-2.3.3.1-sublimation.md) (`#L168-L181`), [ponded-water evaporation](../2-2.3.4-evaporation-from-ponded-water.md) (`#L184-L200`), and [soil-water evaporation](2-2.3.3.2-soil-water-evaporation.md) (`#L203-L259`), and finally summed into `es_day = max(0., es_max - esleft)` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L261-L262)).

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Unadjusted maximum soil/sublimation ET | 2:2.3.7 | Direct (`es_max = pet * eaj` at [`et_act.f90#L133`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L133)). |
| Soil cover index | 2:2.3.8 | Modified ([`et_act.f90#L123-L132`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L123-L132)): `cover` sums **above-ground** community biomass (`pl_mass(j)%ab_gr_com%m`) and **above-ground** residue (`pl_mass(j)%abg_rsd_tot%m`), adds `+ 0.1 kg ha^-1` inside `Exp(cej * (cover + 0.1))`, and sets `eaj = 0.5` when `hru(j)%sno_mm >= 0.5`. |
| Transpiration-adjusted soil/sublimation ET | 2:2.3.9 | Direct with safeguards ([`et_act.f90#L134-L137`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L134-L137)): adds `+ 1.e-10` in the denominator (`#L134`) and floors `es_max = Max(es_max, 0.)` (`#L137`). |

Demand initialization in [`et_act.f90#L165-L166`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L165-L166):

```fortran
        !! initialize soil evaporation variables
        esleft = es_max
```

Total surface/soil evaporation in [`et_act.f90#L261-L262`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L261-L262):

```fortran
        !! calculate actual amount of evaporation from soil
        es_day = max(0.,es_max - esleft)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $CV$ | `cover` | Sum of `pl_mass(j)%ab_gr_com%m` and `pl_mass(j)%abg_rsd_tot%m` (`kg ha^-1`) |
| $cov_{sol}$ | `eaj` | Computed soil cover index (`0.5` if `sno_mm >= 0.5`, else `Exp(-5.e-5 * (cover + 0.1))`) |
| $E'_o$ | `pet` | Remaining PET after canopy evaporation (`pet_day - canev`, `mm H2O`) |
| $E_t$ | `ep_max` | HRU maximum transpiration from [Section 2:2.3.2](../2-2.3.2-transpiration.md) (`mm H2O`) |
| $E_s$ | `pet * eaj` | Unadjusted maximum sublimation/soil evaporation assigned to `es_max` before plant-demand reduction (`mm H2O`) |
| $E'_s$ | `es_max`, `esleft` | Adjusted maximum sublimation/soil evaporation and initial remaining demand (`mm H2O`) |

### Changes from SWAT 2009

SWAT+ sums above-ground community biomass (`pl_mass(j)%ab_gr_com%m`) and above-ground residue (`pl_mass(j)%abg_rsd_tot%m`) with a `+ 0.1 kg ha^-1` offset, applies `sno_mm >= 0.5` (`0.5` floor), adds a `+ 1.e-10` denominator guard in `2:2.3.9`, and routes remaining `es_max` sequentially through snow sublimation, ponded wetlands/paddies, and soil evaporation.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:2.3.3, Eqs. 2:2.3.7–2:2.3.9. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Ritchie, J. T. (1972). A model for predicting evaporation from a row crop with incomplete cover. *Water Resources Research*, 8(5), 1204–1213. [DOI](https://doi.org/10.1029/WR008i005p01204)
