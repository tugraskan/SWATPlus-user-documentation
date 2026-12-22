# Phosphorus Stress

Like nitrogen stress, phosphorus stress quantifies deficiency by comparing actual and optimal plant phosphorus levels. Stress varies nonlinearly from $0.0$ at optimal phosphorus content to $1.0$ when plant phosphorus drops to $50\%$ or less of the optimal target:

$$
pstrs = 1 - \frac{\phi_p}{\phi_p + \exp\!\left(3.535 - 0.02597\,\phi_p\right)} \qquad \text{5:3.1.8}
$$

where:

- $pstrs$ is daily phosphorus stress ($0\text{--}1$).
- $\phi_p$ is the phosphorus stress scaling factor.

The scaling factor depends on how close the plant is to its optimal phosphorus content:

$$
\phi_p = 200\,\left(\frac{bio_P}{bio_{P,\text{opt}}} - 0.5\right) \qquad \text{5:3.1.9}
$$

where:

- $\phi_p$ is the phosphorus stress scaling factor.
- $bio_P$ is the actual mass of phosphorus in the above-ground biomass (kg P/ha).
- $bio_{P,\text{opt}}$ is the optimal mass of phosphorus in the above-ground biomass for the current growth stage (kg P/ha).

Unlike nitrogen stress, no plant group is exempt from phosphorus stress ($pstrs$ is evaluated for both legumes and non-legumes), and SWAT+ evaluates both $bio_P$ and $bio_{P,\text{opt}}$ on above-ground plant mass and does not adjust the result for the uptake of the day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.1.8 Phosphorus stress | $pstrs = 1 - \frac{\phi_p}{\phi_p + \exp\!\left(3.535 - 0.02597\,\phi_p\right)}$ | **Stored as its complement in `nuts`**, called from `pl_pup` |
| 5:3.1.9 Phosphorus scaling factor | $\phi_p = 200\,\left(\frac{bio_P}{bio_{P,\text{opt}}} - 0.5\right)$ | **Exact match in `nuts`**, with `0.0001` added to the denominator |

Phosphorus satisfaction factor `strsp = 1 - pstrs` is evaluated at the end of root-zone phosphorus uptake in [`pl_pup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L83-L84):

```fortran
      !! compute phosphorus stress
      call nuts(pl_mass(j)%ab_gr(ipl)%p, up2(ipl), pcom(j)%plstr(ipl)%strsp)
```

Notice `nuts` (owned in [Nitrogen Stress](nitrogen-stress.md)) handles the scaling formula (Equation 5:3.1.9) and logistic satisfaction curve (Equation 5:3.1.8) identically for nitrogen and phosphorus, including the `.0001` denominator offset, `< 99.` upper saturation threshold, and `u2 <= 1.e-6` zero-stress guard.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pstrs$ | `1. - pcom(j)%plstr(ipl)%strsp` | Set in `pl_pup` |
| $\phi_p$ | `uu` | Local value in `nuts` before the curve is applied |
| $bio_P$, $bio_{P,\text{opt}}$ (kg P/ha) | `pl_mass(j)%ab_gr(ipl)%p`, `up2(ipl)` | Above-ground phosphorus and target from `pl_pupd`; see [Phosphorus Uptake](../../optimal-growth/nutrient-uptake-by-plants/phosphorus-uptake.md) |

### Changes from SWAT 2009

SWAT+ computes phosphorus stress from above-ground plant phosphorus (`ab_gr%p`) relative to above-ground target `up2` (`pl_pupd`) rather than whole-plant biomass.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.1.4, Eqs. 5:3.1.8–5:3.1.9 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
