# 2:2.3.3 Sublimation and Evaporation from the Soil

The amount of sublimation and soil evaporation will be impacted by the degree of shading. On non-ponded HRUs, the maximum amount of sublimation/soil evaporation on a given day is calculated as:

$$E_s = E'_o \cdot cov_{sol}$$                                                                                                                                                   2:2.3.7

where $E_s$ is the maximum sublimation/soil evaporation on a given day (`mm H2O`), $E'_o$ is the potential evapotranspiration adjusted for evaporation of free water in the canopy (`mm H2O`), and $cov_{sol}$ is the soil cover index. The soil cover index is calculated:

$$cov_{sol} = \exp(-5.0 \times 10^{-5} \cdot CV)$$                                                                                                                  2:2.3.8

where $CV$ is the aboveground biomass and aboveground residue (`kg ha^-1`). If the snow water content is greater than or equal to `0.5 mm H2O`, the soil cover index is set to `0.5`.

The maximum amount of sublimation/soil evaporation is reduced during periods of high plant water use with the relationship:

$$E'_s = \min\left[E_s, \frac{E_s \cdot E'_o}{E_s + E_t}\right]$$                                                                                                                                         2:2.3.9

where $E'_s$ is the maximum sublimation/soil evaporation adjusted for plant water use on a given day (`mm H2O`), $E_s$ is the maximum sublimation/soil evaporation on a given day (`mm H2O`), $E'_o$ is the potential evapotranspiration adjusted for evaporation of free water in the canopy (`mm H2O`), and $E_t$ is the maximum transpiration on a given day (`mm H2O`). When $E_t$ is low, $E'_s \rightarrow E_s$. However, as $E_t$ approaches $E'_o$, $E'_s \rightarrow E_s / (1 + cov_{sol})$.

### Source Code Implementation

In [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L122-L137), SWAT+ computes `eaj` (`cov_sol`) and `es_max`. Note that when standing water is present on a wetland or paddy HRU (`wet(j)%flo > 0.`), [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L147) immediately replaces `es_max` with the ponded-water evaporation equation (Section 2:2.3.4); otherwise (`wet(j)%flo <= 0.`), [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L150-L158) applies the `pet_day < es_max + ep_max` cap (see Section 2:2.3.2 for the `pet_day` vs `pet` capping defect).

| Equation | Relationship to current SWAT+ code |
| --- | --- |
| 2:2.3.7 | Direct (`es_max = pet * eaj`). |
| 2:2.3.8 | Modified: `cover` sums **above-ground** community biomass (`pl_mass(j)%ab_gr_com%m`) and **above-ground** residue (`pl_mass(j)%abg_rsd_tot%m`), adds `+ 0.1 kg ha^-1` inside `Exp(cej * (cover + 0.1))`, and uses `hru(j)%sno_mm >= 0.5`. |
| 2:2.3.9 | Direct with safeguards: adds `+ 1.e-10` in the denominator (`#L134`) and floors `es_max = Max(es_max, 0.)` (`#L137`). |

From [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L123-L137):

```fortran
        cej = -5.e-5
        eaj = 0.
        es_max = 0.
        eos1 = 0.
        cover = pl_mass(j)%ab_gr_com%m + pl_mass(j)%abg_rsd_tot%m
        if (hru(j)%sno_mm >= 0.5) then
          eaj = 0.5
        else
          eaj = Exp(cej * (cover + 0.1))
        end if
        es_max = pet * eaj
        eos1 = pet / (es_max + ep_max + 1.e-10)
        eos1 = es_max * eos1
        es_max = Min(es_max, eos1)
        es_max = Max(es_max, 0.)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $CV$ | `cover` | Sum of `pl_mass(j)%ab_gr_com%m` and `pl_mass(j)%abg_rsd_tot%m` (`kg ha^-1`) |
| Snow water equivalent | `hru(j)%sno_mm` | HRU snowpack state (initialized from [`snow_init` in `snow.sno`](../../../../../introduction-1/hydrology/snow.sno/snow_init.md)) |
| $E'_o$ | `pet` | Remaining PET after canopy evaporation (`pet_day - canev`, `mm H2O`) |
| $E_t$ | `ep_max` | HRU maximum transpiration (`mm H2O`) |
| $E'_s$ | `es_max` | Calculated maximum sublimation/soil evaporation (`mm H2O`) |

### Related literature

* Ritchie (1972) — *Inherited from SWAT 2009* (cited in the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf); not independently opened).
* `+ 0.1` cover offset, `sno_mm >= 0.5` comparison, `+ 1.e-10` denominator guard, and `Max(es_max, 0.)` floor — *Code-only safeguard*.
