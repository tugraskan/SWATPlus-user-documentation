# Water Uptake by Plants

Potential plant water uptake from the soil surface down to any depth $z$ ($\text{mm}$) within the root zone is modeled with an exponential depth-distribution function:

$$
w_{\text{up},z} = \frac{E_t}{1 - \exp(-\beta_w)}\,\left[1 - \exp\!\left(-\beta_w\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.2.1}
$$

where:

- $w_{\text{up},z}$ is the potential water uptake from the soil surface to depth $z$ ($\text{mm H}_{2}\text{O}$).
- $E_t$ is the maximum plant transpiration rate on a given day ($\text{mm H}_{2}\text{O}$).
- $\beta_w$ is the water-use distribution parameter.
- $z$ is depth below the soil surface ($\text{mm}$).
- $z_{\text{root}}$ is the plant rooting depth ($\text{mm}$).

For each soil layer $ly$, potential water uptake equals the cumulative uptake to the bottom boundary minus the cumulative uptake to the top boundary:

$$
w_{\text{up},ly} = w_{\text{up},zl} - w_{\text{up},zu} \qquad \text{5:2.2.2}
$$

where:

- $w_{\text{up},ly}$ is potential water uptake from layer $ly$ ($\text{mm H}_{2}\text{O}$).
- $w_{\text{up},zl}$ is the potential uptake from the surface to the lower boundary of the layer ($\text{mm H}_{2}\text{O}$).
- $w_{\text{up},zu}$ is the potential uptake from the surface to the upper boundary of the layer ($\text{mm H}_{2}\text{O}$).

Because root density concentrates near the surface, SWAT+ sets $\beta_w = 10$ by default (so $50\%$ of potential demand originates in the top $6\%$ of the root zone, as illustrated in Figure 5:2-3).

![Figure 5:2-3: Depth distribution of water uptake](../../../../.gitbook/assets/og3.jpg)

Actual layer water uptake depends on overlying demand compensation ([Actual Water Uptake](actual-water-uptake.md)) and soil water or salinity limits ([Impact of Low Soil Water Content](impact-of-low-soil-water-content.md)).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.2.1 Cumulative potential uptake | $w_{\text{up},z} = \frac{E_t}{1 - \exp(-\beta_w)}\,\left[1 - \exp\!\left(-\beta_w\,\frac{z}{z_{\text{root}}}\right)\right]$ | **Exact match in `pl_waterup`** with `uptake%water_dis` fixed at `10.` |
| 5:2.2.2 Potential uptake of a layer | $w_{\text{up},ly} = w_{\text{up},zl} - w_{\text{up},zu}$ | **Implicit in `pl_waterup`**: the running total `sum` less the previous total `sump`; see [Actual Water Uptake](actual-water-uptake.md) |

The depth normalization denominator $1 - \exp(-\beta_w)$ is precomputed once during basin parameter initialization in [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L55):

```fortran
         uptake%water_norm = 1. - exp(-uptake%water_dis)
```

Inside [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L111-L126), SWAT+ loops downward through soil layers until reaching `root_dep` and evaluates cumulative potential uptake `sum` using `uptake%water_dis` (`10.` default) and `uptake%water_norm`:

```fortran
        do k = 1, soil(j)%nly

          if (ir > 0) exit

          if (pcom(j)%plg(ipl)%root_dep <= soil(j)%phys(k)%d) then
            gx = pcom(j)%plg(ipl)%root_dep
            ir = k
          else
            gx = soil(j)%phys(k)%d
          end if

          if (pcom(j)%plg(ipl)%root_dep <= 0.01) then
            sum = epmax(ipl) / uptake%water_norm
          else
            sum = epmax(ipl) * (1. - Exp(-uptake%water_dis * gx / pcom(j)%plg(ipl)%root_dep)) / uptake%water_norm
          end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $E_t$ ($\text{mm H}_{2}\text{O}$) | `epmax(ipl)` | Plant share of potential transpiration in `pl_community`; see [Transpiration](../../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.2-transpiration.md) |
| $\beta_w$, $1 - \exp(-\beta_w)$ | `uptake%water_dis`, `uptake%water_norm` | Basin water uptake distribution (`10.`) initialized in `basin_prm_default` |
| $z_{\text{root}}$ (mm) | `pcom(j)%plg(ipl)%root_dep` | Computed in `pl_root_gro`; see [Root Development](../potential-growth/root-development.md) |
| $w_{\text{up},z}$, $w_{\text{up},zl}$, $w_{\text{up},zu}$ ($\text{mm H}_{2}\text{O}$) | `sum`, `sump` | Totals to the lower and upper boundary of layer `k` in `pl_waterup` |
| $w_{\text{up},ly}$ ($\text{mm H}_{2}\text{O}$) | `sum - sump` | Evaluated within `wuse` in `pl_waterup` |
| $z$ (mm) | `gx` | Lower layer depth, or root depth in the last rooted layer |

### Changes from SWAT 2009

SWAT+ moves `ubw` / `uobw` into `uptake%water_dis` / `uptake%water_norm` (`basin_prm_default`), skips the legacy $0.25\,AWC$ low-soil-water exponential throttle, and forces layer-2 uptake compensation inside `pl_waterup`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.2, Eqs. 5:2.2.1–5:2.2.2 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
