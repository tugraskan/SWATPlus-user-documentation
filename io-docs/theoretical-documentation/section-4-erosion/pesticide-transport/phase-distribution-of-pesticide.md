# Phase Distribution of Pesticide

Pesticide in the soil environment can be transported in solution or attached to sediment. The partitioning of a pesticide between the solution and soil phases is defined by the soil adsorption coefficient, the ratio of pesticide concentration in the solid phase to pesticide concentration in the liquid phase:

$$K_p = \frac{C_{\text{solidphase}}}{C_{\text{solution}}} \qquad \text{4:3.1.1}$$

where:

* $K_p$ is the soil adsorption coefficient ((mg/kg)/(mg/L) or $\text{m}^{3}\text{/ton}$),
* $C_{\text{solidphase}}$ is the concentration of pesticide sorbed to the solid phase (mg chemical/kg solid material or g/ton), and
* $C_{\text{solution}}$ is the concentration of pesticide in solution (mg chemical/L solution or g/ton).

Equation 4:3.1.1 assumes that pesticide sorption is linear with concentration and instantaneously reversible. Because pesticide partitioning depends upon the amount of organic material in the soil, the soil adsorption coefficient input to the model is normalized for soil organic carbon content ($K_{oc}$). The effective soil adsorption coefficient is calculated:

$$K_p = K_{oc}\,\frac{orgC}{100} \qquad \text{4:3.1.2}$$

where:

* $K_p$ is the soil adsorption coefficient ((mg/kg)/(mg/L)),
* $K_{oc}$ is the soil adsorption coefficient normalized for soil organic carbon content ((mg/kg)/(mg/L) or $\text{m}^{3}\text{/ton}$), and
* $orgC$ is the percent organic carbon in the soil layer (%).

Together with drainable porosity, soil bulk density, and soil layer thickness, $K_p$ determines the total partitioning capacity term used by soluble transport and sediment detachment calculations.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Solid-solution equilibrium | 4:3.1.1 | Implicit ([`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44-L47), [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35-L38)). Embedded in `zdb1 = ul + kd * bd * thick`. |
| Organic-carbon partition coefficient | 4:3.1.2 | Direct in [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44) (`koc * cbn(ly) / 100.`); unit discrepancy in [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35) (`koc * tot(1)%c / 100.`). |

In [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44-L47), SWAT+ evaluates Equation 4:3.1.2 for each soil layer `ly` using layer percent organic carbon `soil1(ihru)%cbn(ly)` (%) and constructs the combined water-plus-solid storage factor `zdb1` (mm) from drainable porosity `soil(j)%phys(ly)%ul`, bulk density `soil(j)%phys(ly)%bd`, and layer thickness `soil(j)%phys(ly)%thick`:

[`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44-L47)

```fortran
            kd = pestdb(ipest_db)%koc * soil1(ihru)%cbn(ly) / 100.
            !! BUG FIX: was phys(1) for bd and thick - must use layer ly
            zdb1 = soil(j)%phys(ly)%ul + kd * soil(j)%phys(ly)%bd * soil(j)%phys(ly)%thick
            !! units: mm + (m^3/ton)*(ton/m^3)*mm = mm
```

Note that `pest_lch` uses `soil(j)%phys(ly)%ul` (drainable porosity above wilting point) rather than total saturation porosity when forming `zdb1`. In [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35) (confirmed by run at this commit in the model-issues log), `kd` instead multiplies `koc` by `soil1(j)%tot(1)%c / 100.` (surface-layer organic carbon mass in kg C/ha rather than `%` carbon; see [Transport of Sorbed Pesticide](transport-of-sorbed-pesticide/README.md)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_p$ | `kd` | Calculated in [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L44) (and [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L35) using `tot(1)%c`; $\text{m}^{3}\text{/Mg}$) |
| $C_{\text{solidphase}}$ | Implicit via `kd` in `zdb1` | Sorbed pesticide concentration (g/ton; solved explicitly in [Transport of Sorbed Pesticide](transport-of-sorbed-pesticide/README.md)) |
| $C_{\text{solution}}$ | `co` in `pest_lch` (via `zdb1`) | Dissolved pesticide concentration (mg/L; see [Movement of Soluble Pesticide](movement-of-soluble-pesticide.md)) |
| $K_{oc}$ | `pestdb(ipest_db)%koc` | [soil\_ads](../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| $orgC$ | `soil1(ihru)%cbn(ly)` (`pest_pesty` reads `soil1(j)%tot(1)%c`) | [carbon](../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` (%) |

### Changes from SWAT 2009

* Replaces full-saturation water capacity with layer drainable porosity above wilting point in the combined water-and-solid partitioning term, and indexes soil bulk density and thickness by the current layer rather than layer 1.
* Moves the organic carbon and adsorption inputs from legacy soil and pesticide files into the SWAT+ files summarized in Table 4:3-1.

Table 4:3-1: SWAT+ input variables that pertain to pesticide phase partitioning.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SOL_CBN` | `soil1(ihru)%cbn(ly)` | [carbon](../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` |
| `SKOC` | `pestdb(ipest_db)%koc` | [soil\_ads](../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.1, Eqs. 4:3.1.1–4:3.1.2, Table 4:3-1, p. 281. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=306)
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer models of watershed hydrology* (pp. 909–1000). Water Resources Publications.
