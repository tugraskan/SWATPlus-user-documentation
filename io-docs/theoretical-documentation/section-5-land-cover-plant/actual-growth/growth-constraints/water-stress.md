# Water Stress

Water stress ranges from $0.0$ under optimal soil water conditions to $1.0$ when actual plant water uptake falls completely below maximum transpiration demand. Daily water deficit stress compares actual plant transpiration to potential maximum plant transpiration:

$$
wstrs = 1 - \frac{E_{t,\text{act}}}{E_t} = 1 - \frac{w_{\text{actualup}}}{E_t} \qquad \text{5:3.1.1}
$$

where:

- $wstrs$ is daily water stress ($0\text{--}1$).
- $E_{t,\text{act}}$ is actual daily plant transpiration ($\text{mm H}_{2}\text{O}$).
- $E_t$ is maximum plant transpiration on a given day ($\text{mm H}_{2}\text{O}$).
- $w_{\text{actualup}}$ is total daily plant water uptake ($\text{mm H}_{2}\text{O}$).

Maximum transpiration is described in [Transpiration](../../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.2-transpiration.md) and plant water uptake in [Actual Water Uptake](../../optimal-growth/water-uptake-by-plants/actual-water-uptake.md).

Excess water also limits growth, because roots need air. SWAT+ evaluates aeration stress when the water in the soil profile exceeds field capacity. The degree of saturation above field capacity is:

$$
f_{\text{sat}} = \frac{SW - FC}{SAT - FC} \qquad \text{5:3.1.2}
$$

where:

- $f_{\text{sat}}$ is the degree of saturation above field capacity (dimensionless).
- $SW$ is the amount of water in the soil profile ($\text{mm H}_{2}\text{O}$).
- $FC$ is the water content of the soil profile at field capacity ($\text{mm H}_{2}\text{O}$).
- $SAT$ is the water content of the soil profile at saturation ($\text{mm H}_{2}\text{O}$).

The amount by which it exceeds the critical value for the crop is scaled to a percentage:

$$
\phi_a = 100\,\frac{f_{\text{sat}} - f_{\text{crit}}}{1.0001 - f_{\text{crit}}} \qquad \text{5:3.1.3}
$$

where:

- $\phi_a$ is the scaled excess of saturation above the critical value (%).
- $f_{\text{sat}}$ is the degree of saturation above field capacity (dimensionless).
- $f_{\text{crit}}$ is the critical degree of saturation for the crop (dimensionless).

Aeration stress then rises from 0 at the critical saturation toward 1 in a fully saturated profile:

$$
astrs = \frac{\phi_a}{\phi_a + \exp\!\left(2.9014 - 0.03867\,\phi_a\right)} \qquad \text{when } \phi_a > 0 \qquad \text{5:3.1.4}
$$

where:

- $astrs$ is the aeration stress for a given day (dimensionless).
- $\phi_a$ is the scaled excess of saturation above the critical value (%).

When salt modeling is enabled, root-zone salinity adds a further stress, described in [Impact of Low Soil Water Content](../../optimal-growth/water-uptake-by-plants/impact-of-low-soil-water-content.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.1.1 Water stress | $wstrs = 1 - \frac{E_{t,\text{act}}}{E_t} = 1 - \frac{w_{\text{actualup}}}{E_t}$ | **Stored as its complement in `pl_waterup`**: `strsw = sum_wuse / epmax(ipl)`, or `1.` when demand is not above `1.e-6` mm |
| 5:3.1.2 Saturation above field capacity | $f_{\text{sat}} = \frac{SW - FC}{SAT - FC}$ | **Added in `pl_waterup`**, evaluated only when `sw > sumfc` |
| 5:3.1.3 Scaled excess saturation | $\phi_a = 100\,\frac{f_{\text{sat}} - f_{\text{crit}}}{1.0001 - f_{\text{crit}}}$ | **Added in `pl_waterup`** |
| 5:3.1.4 Aeration stress | $astrs = \frac{\phi_a}{\phi_a + \exp\!\left(2.9014 - 0.03867\,\phi_a\right)} \qquad \text{when } \phi_a > 0$ | **Added in `pl_waterup`**, stored as its complement `strsa` |

Excess-moisture aeration stress (`strsa`) is evaluated whenever profile water exceeds field capacity (`soil(j)%sumfc`) in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L82-L90):

```fortran
      if (soil(j)%sw > soil(j)%sumfc) then
        satco = (soil(j)%sw - soil(j)%sumfc) / (soil(j)%sumul - soil(j)%sumfc)
        scparm = 100. * (satco - pldb(idp)%aeration) / (1.0001 - pldb(idp)%aeration)
        if (scparm > 0.) then
          pcom(j)%plstr(ipl)%strsa = 1. - (scparm / (scparm + Exp(2.9014 - .03867 * scparm)))
        else
          pcom(j)%plstr(ipl)%strsa = 1.
        end if
      end if
```

Following root-zone water extraction (`sum_wuse`), [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L221-L231) records salinity satisfaction `strss` (from `reduc_salt_min`, owned in [Impact of Low Soil Water Content](../../optimal-growth/water-uptake-by-plants/impact-of-low-soil-water-content.md)) and water satisfaction `strsw = sum_wuse / epmax(ipl)` (equal to $1 - wstrs$; defaulted to `1.` at lines 93–94 when `epmax(ipl) <= 1.e-6`):

```fortran
        pcom(j)%plstr(ipl)%strss = 1
        if(salt_tol_sim.eq.1) then
          if(cs_db%num_salts.gt.0) then
            pcom(j)%plstr(ipl)%strss = reduc_salt_min
          endif
        endif

        !new epco adjustment requires epmax adjustment of water stress is too high
        pcom(j)%plstr(ipl)%strsw = sum_wuse / epmax(ipl)

        ep_day = ep_day + sum_wuse
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $wstrs$ | `1. - pcom(j)%plstr(ipl)%strsw` | Computed in `pl_waterup` |
| $E_{t,\text{act}}$, $w_{\text{actualup}}$ ($\text{mm H}_{2}\text{O}$) | `sum_wuse` | Total uptake of the plant in `pl_waterup` |
| $E_t$ ($\text{mm H}_{2}\text{O}$) | `epmax(ipl)` | Share of maximum transpiration, set in `pl_community` |
| $SW$, $FC$, $SAT$ ($\text{mm H}_{2}\text{O}$) | `soil(j)%sw`, `soil(j)%sumfc`, `soil(j)%sumul` | Profile totals above the wilting point |
| $f_{\text{crit}}$ | `pldb(idp)%aeration` | Critical saturation in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md); `0.2` when not positive |
| $f_{\text{sat}}$, $\phi_a$ | `satco`, `scparm` | Local values in `pl_waterup` |
| $astrs$ | `1. - pcom(j)%plstr(ipl)%strsa` | `strsa` is reset to `1.` daily in `hru_control` |

### Changes from SWAT 2009

SWAT+ stores water stress as satisfaction `strsw = 1 - wstrs` in `pl_waterup` and adds waterlogging aeration stress (`strsa`) plus optional salt-tolerance stress (`strss`).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.1.1, Eq. 5:3.1.1 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
