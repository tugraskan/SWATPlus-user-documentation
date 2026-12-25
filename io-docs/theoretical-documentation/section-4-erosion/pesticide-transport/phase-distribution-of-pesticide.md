# Phase Distribution of Pesticide

Pesticide in the soil environment is partitioned between the dissolved phase in soil water and the sorbed phase attached to soil solids. The equilibrium partitioning between solid and liquid phases is defined by the soil adsorption coefficient:

$$K_p = \frac{C_{\text{solidphase}}}{C_{\text{solution}}} \qquad \text{4:3.1.1}$$

where:

* $K_p$ is the soil adsorption coefficient ($\text{(mg/kg)/(mg/L)}$ or $\text{m}^{3}\text{/ton}$),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to the solid phase ($\text{mg chemical/kg solid material}$ or $\text{g/ton}$), and
* $C_{\text{solution}}$ is the concentration of pesticide in solution ($\text{mg chemical/L solution}$ or $\text{g/ton}$).

Equation 4:3.1.1 assumes that pesticide sorption is linear with concentration and instantaneously reversible. Because pesticide sorption depends strongly on soil organic matter content, the input adsorption parameter is normalized by soil organic carbon content ($K_{oc}$). The effective soil adsorption coefficient is computed from the organic-carbon partition coefficient and the soil organic carbon fraction:

$$K_p = K_{oc} \cdot \frac{orgC}{100} \qquad \text{4:3.1.2}$$

where:

* $K_p$ is the soil adsorption coefficient ($\text{(mg/kg)/(mg/L)}$),
* $K_{oc}$ is the soil adsorption coefficient normalized for soil organic carbon ($\text{(mg/kg)/(mg/L)}$ or $\text{m}^{3}\text{/ton}$), and
* $orgC$ is the percent organic carbon in the soil layer ($\text{\%}$).

Together with the drainable porosity, soil bulk density, and soil layer thickness, $K_p$ determines the total partitioning capacity term used by both soluble transport and sediment detachment calculations.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Solid-solution equilibrium | 4:3.1.1 | Implicit (`pest_lch`, `pest_pesty`). Embedded in `zdb1 = ul + kd * bd * thick`. |
| Organic-carbon partition coefficient | 4:3.1.2 | Direct in `pest_lch` (`koc * cbn(ly) / 100.`); unit discrepancy in `pest_pesty` (`koc * tot(1)%c / 100.`). |

In [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44-L47), SWAT+ evaluates Equation 4:3.1.2 for each soil layer `ly` using layer percent organic carbon `soil1(ihru)%cbn(ly)` (`%`) and constructs the combined water-plus-solid storage factor `zdb1` (`mm`) from drainable porosity `soil(j)%phys(ly)%ul`, bulk density `soil(j)%phys(ly)%bd`, and layer thickness `soil(j)%phys(ly)%thick`:

[`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44-L47)

```fortran
            kd = pestdb(ipest_db)%koc * soil1(ihru)%cbn(ly) / 100.
            !! BUG FIX: was phys(1) for bd and thick - must use layer ly
            zdb1 = soil(j)%phys(ly)%ul + kd * soil(j)%phys(ly)%bd * soil(j)%phys(ly)%thick
            !! units: mm + (m^3/ton)*(ton/m^3)*mm = mm
```

Note that `pest_lch` uses `soil(j)%phys(ly)%ul` (drainable porosity, `(por - wp) * thick`) rather than total saturation porosity when forming `zdb1`. By source reading, [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35) instead multiplies `koc` by `soil1(j)%tot(1)%c / 100.` (total layer-1 organic carbon mass in $\text{kg C/ha}$ rather than `%` carbon; see [Transport of Sorbed Pesticide](transport-of-sorbed-pesticide/README.md)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_p$ | `kd` | Calculated in `pest_lch` (and `pest_pesty` using `tot(1)%c`; $\text{m}^{3}\text{/Mg}$) |
| $C_{\text{solidphase}}$ | Implicit via `kd` in `zdb1` | Sorbed pesticide concentration ($\text{g/ton}$; solved explicitly in [Transport of Sorbed Pesticide](transport-of-sorbed-pesticide/README.md)) |
| $C_{\text{solution}}$ | `co` in `pest_lch` (via `zdb1`) | Dissolved pesticide concentration ($\text{mg/L}$; see [Movement of Soluble Pesticide](movement-of-soluble-pesticide.md)) |
| $K_{oc}$ | `pestdb(ipest_db)%koc` | [soil\_ads](../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| $orgC$ | `soil1(ihru)%cbn(ly)` (`pest_pesty` reads `soil1(j)%tot(1)%c`) | [carbon](../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` ($\text{\%}$) |

### Changes from SWAT 2009

* SWAT+ replaces the SWAT 2009 full-saturation capacity ($SAT_{ly}$) with drainable porosity (`phys(ly)%ul`) in `zdb1`, and fixes `pest_lch` so `bd` and `thick` are indexed by layer `ly` rather than hardcoded to layer `1`.
* Whereas `pest_lch` evaluates `koc * cbn(ly) / 100.`, `pest_pesty` reads `soil1(j)%tot(1)%c` instead of `cbn(1)`.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.1, Eqs. 4:3.1.1–4:3.1.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer models of watershed hydrology* (pp. 909–1000). Water Resources Publications.
