# USLE

For comparative purposes, SWAT+ prints out soil loss calculated with the Universal Soil Loss Equation (USLE) (Wischmeier and Smith, 1978). **These values are not used by the model; they are for comparison only.** The equation (Williams, 1995) is:

$$sed = 1.292\,EI_{\text{USLE}}\,K_{\text{USLE}}\,C_{\text{USLE}}\,P_{\text{USLE}}\,LS_{\text{USLE}}\,CFRG \qquad \text{4:1.2.1}$$

where:

* $sed$ is the USLE soil loss on a given day (metric tons/ha),
* $EI_{\text{USLE}}$ is the rainfall erosion index ($0.017\text{ m metric ton cm/(m}^{2}\text{ hr)}$),
* $K_{\text{USLE}}$ is the USLE soil erodibility factor ($0.013\text{ metric ton m}^{2}\text{ hr/(m}^{3}\text{ metric ton cm)}$),
* $C_{\text{USLE}}$ is the USLE cover and management factor (dimensionless),
* $P_{\text{USLE}}$ is the USLE support practice factor (dimensionless),
* $LS_{\text{USLE}}$ is the USLE topographic factor (dimensionless), and
* $CFRG$ is the coarse fragment factor (dimensionless).

The rainfall erosion index is described on the [Rainfall Erodibility Index](rainfall-erodibility-index.md) page. The other factors are the same as in [MUSLE](../musle/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily USLE soil loss | 4:1.2.1 | Direct. Calculated for comparison only; see known implementation issues below. |

SWAT+ calculates the soil loss just after the [MUSLE](../musle/README.md) sediment yield. The combined factor `cklsp(j)` already includes the MUSLE constant of 11.8, so the code divides by 11.8 to remove it:

[`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L80-L81)

```fortran
      !! compute erosion with usle (written to output for comparison)
      usle = 1.292 * usle_ei * cklsp(j) / 11.8
```

Like MUSLE, this runs only on days with [surface runoff](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L76-L79). A rainy day without runoff has a USLE soil loss of zero, so long-term totals are lower than the USLE would give for all rainfall.

The result is copied to the landscape loss output as [usle](../../../../swat+-output-files/losses/usle.md). The MUSLE sediment yield in the same output is reported after surface runoff lag, lateral and tile sediment, and conservation practices are applied. The USLE value includes none of these.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons/ha) | `usle` | Calculated from the equation above |
| $EI_{\text{USLE}}$ | `usle_ei` | Calculated from daily rainfall; see [Rainfall Erodibility Index](rainfall-erodibility-index.md) |
| $K_{\text{USLE}}$ | `soil(j)%ly(1)%usle_k` | Input; see [Soil Erodibility Factor](../musle/soil-erodibility-factor.md) |
| $C_{\text{USLE}}$ | `usle_cfac(j)` | Calculated from residue and biomass; see [Cover and Management Factor](../musle/cover-and-management-factor.md) |
| $P_{\text{USLE}}$ | `hru(j)%lumv%usle_p` | Input; see [Support Practice Factor](../musle/support-practice-factor.md) |
| $LS_{\text{USLE}}$ | `hru(j)%lumv%usle_ls` | Calculated from slope and slope length; see [Topographic Factor](../musle/topographic-factor.md) |
| $CFRG$ | `Exp(-.053 * soil(j)%phys(1)%rock)` | Calculated from top-layer rock; see [Coarse Fragment Factor](../musle/coarse-fragment-factor.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **The output files label the wrong unit:** the units row prints [tons](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/output_landscape_module.f90#L462) for USLE soil loss, but the values are in metric tons per hectare (from source reading).

</details>

### Changes from SWAT 2009

* The equation is the same. The cover and management factor in it is calculated differently; see [Cover and Management Factor](../musle/cover-and-management-factor.md).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.2, Eq. 4:1.2.1, p. 260. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=285)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
