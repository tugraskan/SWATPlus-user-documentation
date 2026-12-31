# Chlorophyll a

Chlorophyll $a$ is assumed to be directly proportional to the concentration of phytoplanktonic algal biomass:

$$
\text{chla} = \alpha_0 \cdot \text{algae} \qquad \text{7:3.1.1}
$$

where:

- $\text{chla}$ is the chlorophyll $a$ concentration (μg chla/L).
- $\alpha_0$ is the ratio of chlorophyll $a$ to algal biomass (μg chla/mg alg).
- $\text{algae}$ is the algal biomass concentration (mg alg/L).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Chlorophyll $a$ and algal biomass | 7:3.1.1 | Direct, used in both directions, with a factor of 1000 between mg and μg of chlorophyll $a$. |

At the start of algal calculations, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) converts incoming chlorophyll $a$ concentration `ht3%chla` (`mg chla/L`) to algal biomass `algcon` and `algin` (`mg alg/L`) using `ch_nut(jnut)%ai0` ([chla\_alg](../../../../introduction-1/channels/nutrients.cha/chla_alg.md)):

[ch_watqual4.f90#L158-L159](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L158-L159)

```fortran
        algcon = 1000. * ht3%chla / ch_nut(jnut)%ai0
        algin = 1000. * ht3%chla / ch_nut(jnut)%ai0
```

After updating `algcon_out`, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) converts back to `ht3%chla` (`mg chla/L`):

[ch_watqual4.f90#L232](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L232)

```fortran
        ht3%chla = algcon_out * ch_nut(jnut)%ai0 / 1000.
```

Because `ai0` is in μg chla/mg alg while `ht3%chla` is in mg chla/L, the factor `1000.` aligns the units.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\alpha_0$ | `ch_nut(jnut)%ai0` | [chla_alg](../../../../introduction-1/channels/nutrients.cha/chla_alg.md) in `nutrients.cha`; 50 if the entry is zero or less |
| $\text{algae}$ | `algcon`, `algin` | Calculated from the incoming concentration (mg alg/L) |
| $\text{chla}$ | `ht3%chla` | Carried in mg chla/L |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Outgoing nutrient loads ignore channel storage:** [`ch_watqual4.f90#L332-L341`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L332-L341) calculates outgoing loads from the day's inflow concentration and volume, replacing the stored load released by routing (from source reading).

</details>

### Changes from SWAT 2009

- The relation between chlorophyll $a$ and algal biomass is unchanged.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.1.1, equation 7:3.1.1, p. 468. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=496)
