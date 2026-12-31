# Leaf Senescence

Leaf area index is defined as the area of green leaf per unit area of land (Watson, 1947). As shown in Figure 5:2-2 on [Canopy Cover and Height](canopy-cover-and-height.md), once the maximum leaf area index is reached, $LAI$ remains constant until leaf senescence begins to exceed leaf growth. Once leaf senescence becomes the dominant growth process, the leaf area index of annuals is calculated:

$$LAI = LAI_{\text{sen}}\,\left(\frac{1 - fr_{\text{PHU}}}{1 - fr_{\text{PHU,sen}}}\right)^{r_{\text{sen}}} \qquad \text{if } fr_{\text{PHU,sen}} < fr_{\text{PHU}} < 1 \qquad \text{5:2.1.18}$$

where:

- $LAI$ is the leaf area index for a given day
- $LAI_{\text{sen}}$ is the leaf area index on the last day of leaf growth
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated on the given day
- $fr_{\text{PHU,sen}}$ is the fraction of potential heat units on the last day of leaf growth
- $r_{\text{sen}}$ is the exponent that sets the shape of the decline (1 gives a straight line)

Perennials whose growth is triggered by temperature, including trees, lose their leaves over a period of 15 days once senescence begins:

$$LAI = \left(LAI_{\text{sen}} - LAI_{\text{min}}\right)\,\left(1 - \frac{n}{15}\right) + LAI_{\text{min}} \qquad \text{5:2.1.19}$$

where:

- $LAI$ is the leaf area index on day $n$ of senescence
- $LAI_{\text{sen}}$ is the leaf area index on the last day of leaf growth
- $LAI_{\text{min}}$ is the minimum leaf area index of the species
- $n$ is the number of days since senescence began, from 1 to 15

Perennials whose growth is triggered by moisture lose leaves every day, faster when the weather is dry. Dryness is measured by the ratio of precipitation to potential evapotranspiration over the previous 30 days:

$$\tau = \left(\tau_{\text{low}} - \tau_{\text{high}}\right)\,\exp\!\left(10\,\frac{P}{PET} - 6\right) + \tau_{\text{high}} \qquad \text{if } \frac{P}{PET} < 0.5 \qquad \text{5:2.1.20}$$

where:

- $\tau$ is the time to turn over the leaf area (months)
- $\tau_{\text{low}}$ is the turnover time when moisture stress is lowest (months)
- $\tau_{\text{high}}$ is the turnover time when moisture stress is highest (months)
- $P/PET$ is the ratio of 30-day precipitation to 30-day potential evapotranspiration

When $P/PET$ is 0.5 or more, $\tau = \tau_{\text{low}}$. The value of $\tau$ is kept between $\tau_{\text{high}}$ and $\tau_{\text{low}}$.

$$LAI_i = \max\!\left(LAI_{i-1} - \frac{1}{30\,\tau},\; LAI_{\text{min}}\right) \qquad \text{5:2.1.21}$$

where:

- $LAI_i$ and $LAI_{i-1}$ are the leaf area indices for days $i$ and $i-1$
- $\tau$ is the turnover time (months)
- $LAI_{\text{min}}$ is the minimum leaf area index of the species

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Senescence of annuals | 5:2.1.18 | SWAT+ form of SWAT 2009 equation 5:2.1.19 |
| Senescence of perennials | 5:2.1.19–5:2.1.21 | SWAT+ equations; SWAT 2009 equation 5:2.1.20 is not used; see known implementation issues below |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $LAI$, $LAI_i$, $LAI_{i-1}$ | `pcom(j)%plg(ipl)%lai` | Plant leaf area index |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | See [Canopy Cover and Height](canopy-cover-and-height.md) |
| $LAI_{\text{sen}}$, $fr_{\text{PHU,sen}}$ | `olai`, `dphu` | Saved on each day of leaf growth, which stops at [hu_lai_decl](../../../../introduction-1/databases/plants.plt/untitled-10.md) |
| $r_{\text{sen}}$ | `pldb(idp)%dlai_rate` | [dlai_rate](../../../../introduction-1/databases/plants.plt/untitled-9.md) |
| $LAI_{\text{min}}$ | `pldb(idp)%alai_min` | [lai_min](../../../../introduction-1/databases/plants.plt/lai_min.md) |
| $n$ | `d_senes` | Day counter |
| $\tau$, $\tau_{\text{low}}$, $\tau_{\text{high}}$ | `leaf_tov_mon`, `leaf_tov_min`, `leaf_tov_max` | [leaf_tov_min](../../../../introduction-1/databases/plants.plt/leaf_tov_min.md), [leaf_tov_max](../../../../introduction-1/databases/plants.plt/leaf_tov_max.md) |
| $P/PET$ | `precip_sum / pet_sum` | 30-day [running sums](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L214-L226) |

**Senescence of annuals.** After the heat unit fraction reaches 1, the leaf area keeps its last value. [pl_leaf_senes.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L36-L39):

```fortran
        if (pcom(j)%plcur(ipl)%phuacc > pldb(idp)%dlai .and. pcom(j)%plcur(ipl)%phuacc < 1.) then
          lai_init = pcom(j)%plg(ipl)%lai
          rto = (1. - pcom(j)%plcur(ipl)%phuacc) / (1. - pcom(j)%plg(ipl)%dphu)
          pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%olai * rto ** pldb(idp)%dlai_rate
```

**Senescence of temperature-triggered perennials.** [pl_leaf_senes.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L50-L53):

```fortran
          pcom(j)%plg(ipl)%d_senes = pcom(j)%plg(ipl)%d_senes + 1.
          rto = 1. - (pcom(j)%plg(ipl)%d_senes / 15.)     !! assume 15 day senescence and leaf drop
          pcom(j)%plg(ipl)%lai = (pcom(j)%plg(ipl)%olai - pldb(idp)%alai_min) * rto + pldb(idp)%alai_min
          pcom(j)%plg(ipl)%lai = max (pcom(j)%plg(ipl)%lai, pldb(idp)%alai_min)
```

**Leaf loss of moisture-triggered perennials.** [pl_leaf_senes.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L92-L108):

```fortran
        ppet = wgn_pms(iwgn)%precip_sum / wgn_pms(iwgn)%pet_sum
        if (ppet < 0.5) then
          coef = 1. ! / .36
          exp_co = -10. * ppet + 6.
          leaf_tov_mon = coef * exp (-exp_co) * (pldb(idp)%leaf_tov_min - pldb(idp)%leaf_tov_max) + pldb(idp)%leaf_tov_max
          !leaf_tov_mon = pldb(idp)%leaf_tov_min - (0.5 - ppet) * (pldb(idp)%leaf_tov_min - pldb(idp)%leaf_tov_max) / 0.4
        else
          leaf_tov_mon = pldb(idp)%leaf_tov_min
        end if
        leaf_tov_mon = amin1 (leaf_tov_mon, pldb(idp)%leaf_tov_min)
        leaf_tov_mon = max (leaf_tov_mon, pldb(idp)%leaf_tov_max)
        !! daily turnover - from monthly turnover rate
        pcom(j)%plcur(ipl)%leaf_tov = (1. / (30. * leaf_tov_mon))

        !! assume an lai-biomass relationship - linear with slope = 0.0002 LAI/leaf biomass(kg/ha) ***should be plant parm in plants.plt
        pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%lai - pcom(j)%plcur(ipl)%leaf_tov
        pcom(j)%plg(ipl)%lai = max (pcom(j)%plg(ipl)%lai, pldb(idp)%alai_min)
```

**Leaf mass.** Leaf fall moves leaf biomass to surface residue, and part of its nitrogen and phosphorus to the stem.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **No carbon in dropped leaves:** Temperature-triggered perennials record no carbon in the dropped leaves ([`pl_leaf_senes.f90#L67-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L67-L69)) (from source reading).
* **Repeated removal of leaf nutrients:** Both perennial routines move 60% of all remaining leaf nitrogen and phosphorus to the stem on every day of leaf loss, not 60% of what is in the dropped leaves ([`pl_leaf_senes.f90#L71-L75`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L71-L75), [`pl_leaf_senes.f90#L114-L118`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L114-L118)) (from source reading).

</details>

### Changes from SWAT 2009

- Annual senescence can follow a curve set by an exponent.
- Temperature-triggered perennials lose leaves over 15 days, and moisture-triggered perennials lose them according to the recent weather.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1.2, Equations 5:2.1.19–5:2.1.20, pp. 323–324. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=349)
- Watson, D.J. 1947. Comparative physiological studies on the growth of field crops. 1. Variation in net assimilation rate and leaf area index between species and varieties and within and between years. Ann. Bot. N.S. 11:41-76.
