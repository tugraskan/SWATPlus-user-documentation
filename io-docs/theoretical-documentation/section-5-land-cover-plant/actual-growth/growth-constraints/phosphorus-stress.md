# Phosphorus Stress

Like nitrogen stress, phosphorus stress quantifies deficiency by comparing actual and optimal plant phosphorus levels. Stress varies nonlinearly from $0.0$ at optimal phosphorus content to $1.0$ when plant phosphorus drops to $50\%$ or less of the optimal target:

$$pstrs = 1 - \frac{\phi_p}{\phi_p + \exp\!\left(3.535 - 0.02597\,\phi_p\right)} \qquad \text{5:3.1.8}$$

$$\phi_p = 200\,\left(\frac{bio_P}{bio_{P,\text{opt}}} - 0.5\right) \qquad \text{5:3.1.9}$$

where $pstrs$ is daily phosphorus stress ($0\text{--}1$), $\phi_p$ is the phosphorus stress scaling factor, $bio_P$ is actual mass of phosphorus stored in plant biomass ($\text{kg P/ha}$), and $bio_{P,\text{opt}}$ is optimal mass of phosphorus for the current growth stage ($\text{kg P/ha}$).

Unlike nitrogen stress, no plant group is exempt from phosphorus stress ($pstrs$ is evaluated for both legumes and non-legumes), and SWAT+ evaluates both $bio_P$ and $bio_{P,\text{opt}}$ on above-ground plant mass without an uptake-to-demand floor.

### Source Code Implementation

**Classification: Direct implementation using above-ground pools (`pl_pup` calls shared `nuts` helper on `ab_gr(ipl)%p` vs. `up2(ipl)`).**

Phosphorus satisfaction factor `strsp = 1 - pstrs` is evaluated at the end of root-zone phosphorus uptake in [`pl_pup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_pup.f90#L83-L84):

```fortran
      !! compute phosphorus stress
      call nuts(pl_mass(j)%ab_gr(ipl)%p, up2(ipl), pcom(j)%plstr(ipl)%strsp)
```

Notice `nuts` (owned in [Nitrogen Stress](nitrogen-stress.md)) handles the scaling formula (Equation 5:3.1.9) and logistic satisfaction curve (Equation 5:3.1.8) identically for nitrogen and phosphorus, including the `.0001` denominator offset, `< 99.` upper saturation threshold, and `u2 <= 1.e-6` zero-stress guard.

Table 5:3-1: SWAT+ input variables that pertain to stress on plant growth.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{\text{base}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $T_{\text{opt}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_opt` | Optimal temperature in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| Critical aeration saturation fraction | `pldb(idp)%aeration` | Soil waterlogging stress in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| Community plant stress bypass flag (`0`, `1`, `2`) | `bsn_cc%nostress` | [nostress](../../../../introduction-1/basin-1/codes.bsn/nostress.md) in `codes.bsn` |

### Related literature

Phosphorus stress scaling and response equations (Equations 5:3.1.8–5:3.1.9) follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ computes phosphorus stress from above-ground plant phosphorus (`ab_gr%p`) relative to above-ground target `up2` (`pl_pupd`) rather than whole-plant biomass.
