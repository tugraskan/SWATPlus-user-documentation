# Chlorophyll a

Chlorophyll $a$ is assumed to be directly proportional to the concentration of phytoplanktonic algal biomass:

$$\text{chla} = \alpha_0 \cdot \text{algae} \qquad \text{7:3.1.1}$$

where $\text{chla}$ is the chlorophyll $a$ concentration ($\mu\text{g chla/L}$), $\alpha_0$ is the ratio of chlorophyll $a$ to algal biomass ($\mu\text{g chla/mg alg}$), and $\text{algae}$ is the algal biomass concentration ($\text{mg alg/L}$).

### Source Code Implementation

**Classification: Directly implemented (both incoming conversion from channel chlorophyll $a$ to algal biomass and post-step back-conversion implement Equation 7:3.1.1 in `ch_watqual4`, with a `1000` unit factor between `mg chla/L` and `ug chla/L`).**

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

Because `ai0` is expressed in $\mu\text{g chla/mg alg}$ while `ht3%chla` is carried in $\text{mg chla/L}$, the factor `1000.` aligns units cleanly. Note that when `algcon_out` is held at `algin` (by the `tday <= rt_delt` guard in `wq_semianalyt`), `ht3%chla` remains unchanged unless `algin` exceeds `5000 mg alg/L` or falls below `1.e-6 mg alg/L`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\alpha_0$ ($\mu\text{g chla/mg alg}$) | `ch_nut(jnut)%ai0` (`default 50.`) | [chla\_alg](../../../../introduction-1/channels/nutrients.cha/chla_alg.md) in `nutrients.cha` |
| $\text{algae}$ (`mg alg/L`) | `1000. * ht3%chla / ai0` | Incoming conversion in `ch_watqual4` |
| $\text{chla}$ (`mg chla/L`) | `algcon_out * ai0 / 1000.` | Back-conversion in `ch_watqual4` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
