# Solid-Liquid Partitioning

Pesticide in the active bed layer partitions between pore water and sediment particles, as it does in the [water layer](../pesticide-in-the-water/solid-liquid-partitioning.md). The solids are much more concentrated in the bed, so a larger share of the pesticide is sorbed.

The porosity is the share of the bed volume that is filled with water. It follows from the dry bulk density and the density of the sediment particles:

$$
\phi = 1 - \frac{\rho_b}{\rho_s} \qquad \text{7:4.2.1}
$$

where:

- $\phi$ is the porosity of the bed sediment (dimensionless).
- $\rho_b$ is the dry bulk density of the bed ($\text{g/cm}^3$).
- $\rho_s$ is the particle density ($2.65\ \text{g/cm}^3$).

In a unit volume of bed, the pore water holds the dissolved pesticide and the particles hold the sorbed pesticide. The dissolved fraction is therefore:

$$
F_{d,\text{sed}} = \frac{\phi}{\phi + K_d\,\rho_b} \qquad \text{7:4.2.2}
$$

where:

- $F_{d,\text{sed}}$ is the fraction of the bed pesticide that is dissolved in pore water.
- $\phi$ is the porosity of the bed sediment (dimensionless).
- $K_d$ is the pesticide partition coefficient ($\text{cm}^3/\text{g}$).
- $\rho_b$ is the dry bulk density of the bed ($\text{g/cm}^3$).

The remaining fraction is sorbed to the particles. The dissolved fraction drives the [diffusive exchange](diffusion.md) with the water layer.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.2.1 Bed porosity | $\phi = 1 - \frac{\rho_b}{\rho_s}$ | **Modified**. Computed from the bulk density of the channel. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L111) |
| 7:4.2.2 Dissolved fraction in the bed | $F_{d,\text{sed}} = \frac{\phi}{\phi + K_d\,\rho_b}$ | **Modified**. The porosity appears in the numerator. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L113) |

Benthic porosity and pore-water fraction (`fd2`, corresponding to $F_{d,\text{sed}}$ with $\phi$ in the numerator) execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L108-L113):

```fortran
          !! Benthic partition: fd2 = pore water fraction in benthic sediment
          !! per unit bulk volume: dissolved = por*cw; sorbed = ch_bd*kd*cw
          !! fd2 = por / (por + kd*ch_bd); kd [cm3/g] * ch_bd [g/cm3] = dimensionless
          por = 1. - sd_ch(jrch)%ch_bd / 2.65
          !fd2 = 1. / (por + kd)                              !! ORIGINAL: numerator=1 and bd=1 assumed (wrong)
          fd2 = por / (por + kd * sd_ch(jrch)%ch_bd)         !! CORRECTED
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Porosity $\phi$ | `por` | Calculated |
| Bulk density $\rho_b$ ($\text{g/cm}^3$) | `sd_ch(jrch)%ch_bd` | [dry\_bd](../../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) in `hyd-sed-lte.cha` |
| Particle density $\rho_s$ ($\text{g/cm}^3$) | `2.65` | Built-in constant |
| Dissolved fraction $F_{d,\text{sed}}$ | `fd2` | Calculated |
| Partition coefficient $K_d$ ($\text{cm}^3/\text{g}$) | `kd` | Same value as in the water layer |

### Changes from SWAT 2009

SWAT 2009 derived the bed concentration of solids from volumes and masses and suggested a porosity of 0.5. Its dissolved fraction had 1 in the numerator (equation 7:4.2.6). SWAT+ calculates the porosity from the bulk density and places the porosity in the numerator, so the result is a fraction of the total mass.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.2.1, Eq. 7:4.2.1–7:4.2.7 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
