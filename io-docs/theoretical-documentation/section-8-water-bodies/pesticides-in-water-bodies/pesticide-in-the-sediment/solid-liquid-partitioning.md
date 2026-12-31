# Solid-Liquid Partitioning

As in the water layer, pesticides in the sediment layer partition into particulate and dissolved forms.

### Solid Concentration and Sediment Properties

Calculation of solid-liquid partitioning in the sediment layer requires a solid concentration: the mass of solid particles in the sediment layer divided by the total volume of the layer.

The sediment layer is described by its porosity $\phi$, the fraction of the total volume that is water, and its particle density $\rho_s$, the mass of solids divided by the volume of solids. The fraction of the volume in the solid phase is $1 - \phi$, so the solid concentration is $(1 - \phi) \cdot \rho_s$.

Typical values for fine-grained sediments are $\phi = 0.8\text{--}0.95$ and $\rho_s = 2.4\text{--}2.7 \times 10^6\,\text{g/m}^3$ (Chapra, 1997). Assuming $\phi = 0.8$ and $\rho_s = 2.6 \times 10^6\,\text{g/m}^3$, the concentration of solid particles in the sediment layer is $5.2 \times 10^5\,\text{g/m}^3$.

### Phase Fractions

The fraction of pesticide in each phase is then calculated as:

$$F_{d,\text{sed}} = \frac{1}{\phi + (1 - \phi) \cdot \rho_s \cdot K_d} \qquad \text{8:4.2.6}$$

where:

- $F_{d,\text{sed}}$ is the dissolved pesticide factor in the sediment layer (dimensionless),
- $\phi$ is the porosity (dimensionless),
- $\rho_s$ is the particle density ($\text{g/m}^3$), and
- $K_d$ is the pesticide partition coefficient ($\text{m}^3\text{/g}$).

$$F_{p,\text{sed}} = 1 - F_{d,\text{sed}} \qquad \text{8:4.2.7}$$

where:

- $F_{p,\text{sed}}$ is the particulate pesticide fraction in the sediment layer (dimensionless), and
- $F_{d,\text{sed}}$ is the dissolved pesticide fraction in the sediment layer (dimensionless).

The pesticide partition coefficient $K_d$ used for the sediment layer is the same coefficient computed for [water-column solid-liquid partitioning](../pesticide-in-the-water/solid-liquid-partitioning.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Benthic dissolved factor | 8:4.2.6 | Calculated with fixed constants and limited to `1.`; see known implementation issues below |
| Benthic particulate fraction | 8:4.2.7 | Calculated as `fp2 = 1. - fd2` but not used |

`res_pest` uses the same partition coefficient `kd` as for the [water column](../pesticide-in-the-water/solid-liquid-partitioning.md) ([`res_pest.f90#L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L57)). It first calculates a benthic dissolved fraction from `sediment.res` bulk density ([`res_pest.f90#L63-L66`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L63-L66)) and then replaces it with the lines below. The result is limited to `1.`, and only `fd2` is used later, in [diffusive exchange](diffusion.md) ([`res_pest.f90#L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L125)).

[res_pest.f90#L68-L70](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L68-L70)

```fortran
        fd2 = 1. / (.8 + .026 * kd)
        fd2 = amin1 (1., fd2)
        fp2 = 1. - fd2
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $F_{d,\text{sed}}$ | `fd2` | Calculated in `res_pest` |
| $F_{p,\text{sed}}$ | `fp2` | Calculated in `res_pest` |
| $\phi$ | `0.8` in the active line | Built-in constant |
| $\rho_s$ | Contained in the factor `.026` | Built-in constant |
| $K_d$ | `kd` | Calculated from [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` and [carbon](../../../../introduction-1/reservoirs/sediment.res/carbon.md) in `sediment.res` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Benthic partitioning is replaced by fixed constants:** the dissolved fraction is calculated from the sediment bulk density [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) and then overwritten with `1. / (.8 + .026 * kd)` ([`res_pest.f90#L63-L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L63-L70)). Bulk density has no effect on it, and the sorption term is 20 times smaller than Equation 8:4.2.6 gives for a porosity of 0.8 and a particle density of 2.6 metric tons per cubic meter, which is `0.52 * kd` (from source reading).

</details>

### Changes from SWAT 2009

- SWAT+ takes $K_d$ from the pesticide's organic-carbon adsorption coefficient and the sediment organic carbon, as for the water column, in place of SWAT 2009's octanol-water estimates.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.1, Eqs. 8:4.2.1–8:4.2.7, pp. 555–557. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=584)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
