# Impact of Low Soil Water Content

In legacy SWAT 2009 documentation (Neitsch et al., 2011), as soil water content decreases below $25\%$ of available water capacity ($AWC_{ly}$), increased soil matric suction exponentially throttled potential root water uptake:

$$w''_{\text{up},ly} = w'_{\text{up},ly}\,\exp\!\left[5\,\left(\frac{SW_{ly}}{0.25\,AWC_{ly}} - 1\right)\right] \qquad \text{when } SW_{ly} < 0.25\,AWC_{ly} \qquad \text{5:2.2.4}$$

$$w''_{\text{up},ly} = w'_{\text{up},ly} \qquad \text{when } SW_{ly} \ge 0.25\,AWC_{ly} \qquad \text{5:2.2.5}$$

where $w''_{\text{up},ly}$ is soil-water-adjusted potential uptake ($\text{mm H}_{2}\text{O}$), $w'_{\text{up},ly}$ is compensated potential uptake ($\text{mm H}_{2}\text{O}$), $SW_{ly}$ is available soil water ($\text{mm H}_{2}\text{O}$), and $AWC_{ly}$ is layer available water capacity between field capacity and wilting point ($\text{mm H}_{2}\text{O}$):

$$AWC_{ly} = FC_{ly} - WP_{ly} \qquad \text{5:2.2.6}$$

In SWAT+, Equations 5:2.2.4 and 5:2.2.5 are **not implemented**: layer water extraction is capped directly by layer available soil water above wilting point (see [Actual Water Uptake](actual-water-uptake.md)). When optional salinity modeling is active, SWAT+ instead computes an osmotic salinity reduction factor across root-zone layers from saturated-extract electrical conductivity ($EC_e$) above crop salt threshold $a$ ($\text{dS/m}$):

$$r_{\text{salt}} = \frac{100 - b\,\left(EC_e - a\right)}{100} \qquad \text{for } EC_e > a$$

taking the most limiting root-zone layer factor to set plant salinity stress rather than directly reducing daily layer water uptake.

### Source Code Implementation

**Classification: Replaced/absent (`5:2.2.4`–`5:2.2.5` removed; optional `salt_tol_sim` salinity stress added in `pl_waterup`).**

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

Table: SWAT+ variables replacing legacy low-soil-water uptake throttling in `pl_waterup`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $SW_{ly}$, $AWC_{ly}$ ($\text{mm}$) | `soil(j)%phys(k)%st`, `soil(j)%phys(k)%ul` | Layer soil water (`st`) caps `wuse` directly without `0.25 * AWC` |
| Saturated extract conductivity ($\text{dS/m}$) | `soil_ECe` | Computed from soil salt ions in `pl_waterup` (`salt_tol_sim == 1`) |
| Crop salt threshold & slope | `a_val`, `b_val` | Crop salt tolerance database (`salt_plants`) |
| Salinity growth reduction factor | `reduc_salt_min` -> `strss` | Applied to biomass stress in `pl_biomass_gro` |

### Related literature

The legacy exponential dry-soil extraction equations (Equations 5:2.2.4–5:2.2.6) were documented in Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ removes Equations 5:2.2.4–5:2.2.5 from `pl_waterup` (capping layer water extraction directly at `phys(k)%st`) and adds optional root-zone salinity stress `reduc_salt_min` from soil extract electrical conductivity.
