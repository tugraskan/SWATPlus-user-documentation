# Chlorophyll a

Chlorophyll $a$ is assumed to be directly proportional to the concentration of phytoplanktonic algal biomass:

$$
\text{chla} = \alpha_0 \cdot \text{algae} \qquad \text{7:3.1.1}
$$

where:

- $\text{chla}$ is the chlorophyll $a$ concentration ($\mu\text{g chla/L}$).
- $\alpha_0$ is the ratio of chlorophyll $a$ to algal biomass ($\mu\text{g chla/mg alg}$).
- $\text{algae}$ is the algal biomass concentration ($\text{mg alg/L}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.1.1 Chlorophyll from algal biomass | $\text{chla} = \alpha_0 \cdot \text{algae}$ | **Direct**. Applied in both directions, before and after the biomass balance. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L158-L159) [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L232) |

At the start of algal calculations, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) converts incoming chlorophyll $a$ concentration `ht3%chla` (`mg chla/L`) to algal biomass `algcon` and `algin` (`mg alg/L`) using `ch_nut(jnut)%ai0` ([chla\_alg](../../../../introduction-1/channels/nutrients.cha/chla_alg.md)):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L158-L159)

```fortran
        algcon = 1000. * ht3%chla / ch_nut(jnut)%ai0
        algin = 1000. * ht3%chla / ch_nut(jnut)%ai0
```

After updating `algcon_out`, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) converts back to `ht3%chla` (`mg chla/L`):

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L232)

```fortran
        ht3%chla = algcon_out * ch_nut(jnut)%ai0 / 1000.
```

Because `ai0` is expressed in $\mu\text{g chla/mg alg}$ while `ht3%chla` is carried in $\text{mg chla/L}$, the factor `1000.` aligns units cleanly. Note that when `algcon_out` is held at `algin` (by the `tday <= rt_delt` guard in `wq_semianalyt`), `ht3%chla` remains unchanged unless `algin` exceeds `5000 mg alg/L` or falls below `1.e-6 mg alg/L`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Ratio $\alpha_0$ ($\mu\text{g chla/mg alg}$) | `ch_nut(jnut)%ai0` | [chla\_alg](../../../../introduction-1/channels/nutrients.cha/chla_alg.md); 50 when the entry is zero or negative |
| Algal biomass $\text{algae}$ (mg/L) | `algcon`, `algin`, `algcon_out` | Converted from the incoming chlorophyll concentration |
| Chlorophyll $\text{chla}$ | `ht3%chla` | Carried in mg/L; a factor of 1,000 converts to $\mu\text{g/L}$ |

### Changes from SWAT 2009

SWAT+ keeps the proportional relationship of SWAT 2009. It stores chlorophyll in milligrams per liter.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.1.1, Eq. 7:3.1.1 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
