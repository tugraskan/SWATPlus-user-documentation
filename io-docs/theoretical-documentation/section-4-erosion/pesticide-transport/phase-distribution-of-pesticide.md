# Phase Distribution of Pesticide

Pesticide in the soil environment is partitioned between the dissolved phase in soil water and the sorbed phase attached to soil solids. The equilibrium partitioning between solid and liquid phases is defined by the soil adsorption coefficient:

$$K_p = \frac{C_{\text{solidphase}}}{C_{\text{solution}}} \qquad \text{4:3.1.1}$$

where $K_p$ is the soil adsorption coefficient ($\text{(mg/kg)/(mg/L)}$ or $\text{m}^{3}\text{/ton}$), $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to the solid phase ($\text{mg chemical/kg solid material}$ or $\text{g/ton}$), and $C_{\text{solution}}$ is the concentration of pesticide in solution ($\text{mg chemical/L solution}$ or $\text{g/ton}$). Equation 4:3.1.1 assumes that pesticide sorption is linear with concentration and instantaneously reversible.

Because pesticide sorption depends strongly on soil organic matter content, the input adsorption parameter is normalized by soil organic carbon content ($K_{oc}$). The effective soil adsorption coefficient is computed from the organic-carbon partition coefficient and the soil organic carbon fraction:

$$K_p = K_{oc} \cdot \frac{orgC}{100} \qquad \text{4:3.1.2}$$

where $K_p$ is the soil adsorption coefficient ($\text{(mg/kg)/(mg/L)}$), $K_{oc}$ is the soil adsorption coefficient normalized for soil organic carbon ($\text{(mg/kg)/(mg/L)}$ or $\text{m}^{3}\text{/ton}$), and $orgC$ is the percent organic carbon in the soil layer ($\text{\%}$).

Together with the drainable porosity, soil bulk density, and soil layer thickness, $K_p$ determines the total partitioning capacity term used by both soluble transport and sediment detachment calculations.

### Source Code Implementation

**Classification: Direct implementation (`pest_lch`); pool-unit discrepancy in `pest_pesty`.**

In [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44-L47), SWAT+ evaluates Equation 4:3.1.2 for each soil layer `ly` using layer percent organic carbon `soil1(ihru)%cbn(ly)` (`%`) and constructs the combined water-plus-solid storage factor `zdb1` (`mm`):

```fortran
            kd = pestdb(ipest_db)%koc * soil1(ihru)%cbn(ly) / 100.
            !! BUG FIX: was phys(1) for bd and thick - must use layer ly
            zdb1 = soil(j)%phys(ly)%ul + kd * soil(j)%phys(ly)%bd * soil(j)%phys(ly)%thick
            !! units: mm + (m^3/ton)*(ton/m^3)*mm = mm
```

Note that `pest_lch` uses `soil(j)%phys(ly)%ul` (drainable porosity, `(por - wp) * thick`) rather than total saturation porosity ($SAT_{ly}$ in theoretical text) when forming `zdb1`. By source reading, [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35) instead multiplies `koc` by `soil1(j)%tot(1)%c / 100.` (total layer-1 organic carbon mass in $\text{kg C/ha}$ rather than `%` carbon; see [Transport of Sorbed Pesticide](transport-of-sorbed-pesticide/README.md)).

Table 4:3-1: SWAT+ input variables that pertain to pesticide phase partitioning.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $orgC_{ly}$ (%) | `soil1(ihru)%cbn(ly)` | [carbon](../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` |
| $K_{oc}$ ($\text{(mg/kg)/(mg/L)}$) | `pestdb(ipest_db)%koc` | [soil\_ads](../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| $\rho_{b,ly}$ ($\text{Mg/m}^{3}$) | `soil(j)%phys(ly)%bd` | [bd](../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $depth_{ly}$ (mm) | `soil(j)%phys(ly)%thick` | Layer thickness derived from [dp](../../../introduction-1/soils/soils.sol/dp.md) in `soils.sol` |
| $SAT_{ly}$ vs. drainable water (mm) | `soil(j)%phys(ly)%ul` | `(por - wp) * thick`; drainable soil water capacity |
| $K_p$ ($\text{m}^{3}\text{/Mg}$) | `kd` | Calculated in `pest_lch` (and `pest_pesty` using `tot(1)%c`) |

### Related literature

Pesticide sorption partitioning follows the linear equilibrium model implemented in EPIC (Williams, 1995) and SWAT 2009 (Neitsch et al., 2011).

### Changes from SWAT 2009

- SWAT+ replaces the SWAT 2009 full-saturation capacity ($SAT_{ly}$) with drainable porosity (`phys(ly)%ul`) in `zdb1`, and fixes `pest_lch` so `bd` and `thick` are indexed by layer `ly` rather than hardcoded to layer `1`.
- Whereas `pest_lch` evaluates `koc * cbn(ly) / 100.`, `pest_pesty` reads `soil1(j)%tot(1)%c` instead of `cbn(1)`.
