# Impact of Low Soil Water Content

As soil water content decreases below $25\%$ of available water capacity ($AWC_{ly}$), roots find it harder to extract water. SWAT 2009 represented this with an exponential reduction of potential uptake (Neitsch et al., 2011):

$$
w''_{\text{up},ly} = w'_{\text{up},ly}\,\exp\!\left[5\,\left(\frac{SW_{ly}}{0.25\,AWC_{ly}} - 1\right)\right] \qquad \text{when } SW_{ly} < 0.25\,AWC_{ly} \qquad \text{5:2.2.3}
$$

where:

- $w''_{\text{up},ly}$ is soil-water-adjusted potential uptake ($\text{mm H}_{2}\text{O}$).
- $w'_{\text{up},ly}$ is compensated potential uptake ($\text{mm H}_{2}\text{O}$).
- $SW_{ly}$ is available soil water ($\text{mm H}_{2}\text{O}$).
- $AWC_{ly}$ is layer available water capacity between field capacity and wilting point ($\text{mm H}_{2}\text{O}$).

$$
w''_{\text{up},ly} = w'_{\text{up},ly} \qquad \text{when } SW_{ly} \ge 0.25\,AWC_{ly} \qquad \text{5:2.2.4}
$$

where:

- $w''_{\text{up},ly}$ is soil-water-adjusted potential uptake ($\text{mm H}_{2}\text{O}$).
- $w'_{\text{up},ly}$ is compensated potential uptake ($\text{mm H}_{2}\text{O}$).
- $SW_{ly}$ is available soil water ($\text{mm H}_{2}\text{O}$).
- $AWC_{ly}$ is layer available water capacity between field capacity and wilting point ($\text{mm H}_{2}\text{O}$).

In SWAT+, Equations 5:2.2.3 and 5:2.2.4 are **not implemented**: layer water extraction is capped directly by layer available soil water above wilting point (see [Actual Water Uptake](actual-water-uptake.md)). When optional salinity modeling is active, SWAT+ instead computes an osmotic salinity reduction factor across root-zone layers from saturated-extract electrical conductivity ($EC_e$) above the crop salt threshold:

$$
r_{\text{salt}} = \frac{100 - b\,\left(EC_e - a\right)}{100} \qquad \text{for } EC_e > a \qquad \text{5:2.2.5}
$$

where:

- $r_{\text{salt}}$ is the salinity reduction factor for a soil layer (dimensionless).
- $b$ is the percent reduction in growth per unit of conductivity above the threshold ($\text{\%}$ per dS/m).
- $EC_e$ is the electrical conductivity of the saturated soil extract (dS/m).
- $a$ is the crop salt tolerance threshold (dS/m).

The most limiting layer in the root zone sets the salinity stress on growth. Salinity does not reduce the water taken from each layer.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.2.3 Uptake below 25% of available water | $w''_{\text{up},ly} = w'_{\text{up},ly}\,\exp\!\left[5\,\left(\frac{SW_{ly}}{0.25\,AWC_{ly}} - 1\right)\right] \qquad \text{when } SW_{ly} < 0.25\,AWC_{ly}$ | **Not implemented**: `pl_waterup` limits uptake to layer storage only |
| 5:2.2.4 Uptake at or above 25% of available water | $w''_{\text{up},ly} = w'_{\text{up},ly} \qquad \text{when } SW_{ly} \ge 0.25\,AWC_{ly}$ | **Not implemented**: no `0.25` threshold is tested |
| 5:2.2.5 Salinity reduction factor | $r_{\text{salt}} = \frac{100 - b\,\left(EC_e - a\right)}{100} \qquad \text{for } EC_e > a$ | **Added in `pl_waterup`** when `salt_tol_sim == 1`; limited to between `0.` and `1.` |

No $0.25\,AWC$ exponential reduction factor exists in `pl_waterup`; direct capping by `phys(k)%st` occurs at lines 138 and 148–150 (owned in [Actual Water Uptake](actual-water-uptake.md)). When `salt_tol_sim == 1` and salt species are simulated in a root-zone layer with crop salt tolerance thresholds (`a_val /= 0`), [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L188-L204) computes `reduc_salt` and tracks `reduc_salt_min` across layers (assigned to `strss` at lines 221–226):

```fortran
            if(a_val.ne.0) then
              !if gypsiferous soil, increase a_val by 2 dS/m
              if(salt_soil_type.eq.1) then
                a_val = a_val + 2
              endif
              !calculate fraction of ET if soil_ECe is above the threshold value (a)
              if(soil_ECe.gt.a_val) then
                reduc_salt = (100 - (b_val*(soil_ECe-a_val))) / 100
                if(reduc_salt.gt.1) reduc_salt = 1.
                if(reduc_salt.lt.0) reduc_salt = 0.
              endif
            endif

            !compute salinity stress on crop - take maximum from all soil layers
            if(reduc_salt .lt. reduc_salt_min) then
              reduc_salt_min = reduc_salt
            endif
```

Notice that `reduc_salt` updates crop salinity growth stress `strss` (owned in [Water Stress](../../actual-growth/growth-constraints/water-stress.md)) without reducing layer `wuse`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $SW_{ly}$, $AWC_{ly}$ ($\text{mm}$) | `soil(j)%phys(k)%st`, `soil(j)%phys(k)%ul` | Layer soil water (`st`) caps `wuse` directly without `0.25 * AWC` |
| $w'_{\text{up},ly}$, $w''_{\text{up},ly}$ ($\text{mm H}_{2}\text{O}$) | `wuse`; adjusted value not computed | See [Actual Water Uptake](actual-water-uptake.md) |
| $EC_e$ (dS/m) | `soil_ECe` | Computed from dissolved salt ions in `pl_waterup` |
| $a$, $b$ | `a_val`, `b_val` | Crop salt tolerance data; `a_val` is raised by 2 dS/m in gypsiferous soil |
| $r_{\text{salt}}$ | `reduc_salt` | Smallest layer value `reduc_salt_min` becomes `strss` |

### Changes from SWAT 2009

SWAT+ removes Equations 5:2.2.3–5:2.2.4 from `pl_waterup` (capping layer water extraction directly at `phys(k)%st`) and adds optional root-zone salinity stress `reduc_salt_min` from soil extract electrical conductivity.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.2.2, Eqs. 5:2.2.4–5:2.2.6 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
