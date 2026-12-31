# Phosphorus Stress

As with nitrogen, phosphorus stress is quantified by comparing actual and optimal plant phosphorus levels. SWAT+ makes the comparison for the aboveground plant material. Phosphorus stress varies nonlinearly between 0.0 at optimal phosphorus content and 1.0 when the phosphorus content of the plant is 50% or less of the optimal value:

$$pstrs = 1 - \frac{\phi_p}{\phi_p + \exp\!\left(3.535 - 0.02597\,\phi_p\right)} \qquad \text{5:3.1.11}$$

where:

- $pstrs$ is the phosphorus stress for a given day.
- $\phi_p$ is the scaling factor for phosphorus stress.

The scaling factor is calculated:

$$\phi_p = 200\,\left(\frac{bio_P}{bio_{P,\text{opt}}} - 0.5\right) \qquad \text{5:3.1.12}$$

where:

- $\phi_p$ is the scaling factor for phosphorus stress.
- $bio_P$ is the actual mass of phosphorus stored in aboveground plant material (kg P/ha).
- $bio_{P,\text{opt}}$ is the optimal mass of phosphorus stored in aboveground plant material for the current growth stage (kg P/ha).

Unlike nitrogen stress, phosphorus stress applies to all plants, including those that fix nitrogen. It depends only on the phosphorus content of the plant, not on how much of the day's demand is met. The optimal mass and the demand are described under [Phosphorus Uptake](../../optimal-growth/nutrient-uptake-by-plants/phosphorus-uptake.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Phosphorus stress | 5:3.1.11, 5:3.1.12 | Same curve, applied to aboveground phosphorus. |

SWAT+ stores one minus the stress, so that 1 means no stress. After the day's uptake, [`pl_pup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L83-L84) calls the curve that is also used for nitrogen:

```fortran
      !! compute phosphorus stress
      call nuts(pl_mass(j)%ab_gr(ipl)%p, up2(ipl), pcom(j)%plstr(ipl)%strsp)
```

The limits applied to the curve are shown under [Nitrogen Stress](nitrogen-stress.md). A plant with [no demand on the day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L52-L54) has no phosphorus stress. The optimal mass is [never set below the phosphorus already in the plant](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pupd.f90#L61-L62).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pstrs$ | `1 - pcom(j)%plstr(ipl)%strsp` | Calculated in `nuts` |
| $\phi_p$ | `uu` (first assignment) | Calculated in `nuts` |
| $bio_P$ | `pl_mass(j)%ab_gr(ipl)%p` | Aboveground plant phosphorus |
| $bio_{P,\text{opt}}$ | `up2(ipl)` | Calculated in `pl_pupd` |

### Changes from SWAT 2009

- The stress is based on aboveground plant phosphorus.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.1.4, equations 5:3.1.8–5:3.1.9, p. 349. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=375)
