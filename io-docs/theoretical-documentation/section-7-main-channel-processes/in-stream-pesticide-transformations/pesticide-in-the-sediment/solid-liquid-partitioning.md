# Solid-Liquid Partitioning

Pesticide in the active sediment layer is split between a part dissolved in the pore water and a part sorbed to the solids. The split depends on the partition coefficient, the porosity of the sediment, and the mass of solids in the layer. SWAT+ obtains the porosity from the dry bulk density of the bed:

$$\phi = 1 - \frac{\rho_b}{\rho_s} \qquad \text{7:4.2.1}$$

where:

- $\phi$ is the porosity of the sediment layer.
- $\rho_b$ is the dry bulk density of the channel bed (g/m³).
- $\rho_s$ is the density of the sediment particles, taken as 2.65 × 10⁶ g/m³.

The share of the sediment pesticide that is dissolved is:

$$F_{d,\text{sed}} = \frac{\phi}{\phi + \rho_b\,K_d} \qquad \text{7:4.2.2}$$

where:

- $F_{d,\text{sed}}$ is the fraction of the sediment pesticide that is dissolved.
- $\phi$ is the porosity of the sediment layer.
- $\rho_b$ is the dry bulk density of the channel bed (g/m³).
- $K_d$ is the pesticide partition coefficient (m³/g).

The remaining share is sorbed to the solids. The same partition coefficient is used for the water and the sediment; it is described under [partitioning in the water](../pesticide-in-the-water/solid-liquid-partitioning.md).

SWAT 2009 defined the concentration of solids in the layer as the mass of solids divided by the total volume, which equals one minus the porosity times the particle density. It assumed a porosity of 0.5 and a particle density of 2.6 × 10⁶ g/m³. Those relationships are given in the theory report cited below.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Porosity | 7:4.2.1 | Calculated from bulk density. |
| Dissolved share in the sediment | 7:4.2.2 | Replaces SWAT 2009 equation 7:4.2.6, with porosity in the numerator. |

For each pesticide, [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L111) calculates the porosity:

[ch_rtpest.f90#L111](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L111)

```fortran
          por = 1. - sd_ch(jrch)%ch_bd / 2.65
```

It then calculates [the dissolved share](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L113):

[ch_rtpest.f90#L113](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L113)

```fortran
          fd2 = por / (por + kd * sd_ch(jrch)%ch_bd)         !! CORRECTED
```

The dissolved share is used only in the [diffusion](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L173) between the sediment and the water.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\phi$ | `por` | Calculated above |
| $\rho_b$ | `sd_ch(jrch)%ch_bd` (t/m³) | [dry_bd](../../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) |
| $\rho_s$ | `2.65` (t/m³) | Constant |
| $F_{d,\text{sed}}$ | `fd2` | Calculated above |
| $K_d$ | `kd` (L/kg) | [Partitioning in the water](../pesticide-in-the-water/solid-liquid-partitioning.md) |

### Changes from SWAT 2009

- Porosity is calculated from bulk density instead of assumed to be 0.5.
- The dissolved share is the porosity divided by the sum of porosity and sorption, where SWAT 2009 equation 7:4.2.6 has 1 in the numerator.

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.2.1, equations 7:4.2.1–7:4.2.7, pp. 498–499. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=526)
