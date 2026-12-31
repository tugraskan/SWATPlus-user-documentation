# Solid-Liquid Partitioning

A pesticide in stream water is split between a dissolved part and a part sorbed to suspended sediment. The split depends on the pesticide's partition coefficient and on how much sediment is in the water. The dissolved and particulate fractions are:

$$F_d = \frac{1}{1 + K_d \cdot conc_{\text{sed}}} \qquad \text{7:4.1.1}$$

where:

- $F_d$ is the fraction of the pesticide that is dissolved.
- $K_d$ is the pesticide partition coefficient (m³/g).
- $conc_{\text{sed}}$ is the suspended sediment concentration (g/m³).

$$F_p = \frac{K_d \cdot conc_{\text{sed}}}{1 + K_d \cdot conc_{\text{sed}}} = 1 - F_d \qquad \text{7:4.1.2}$$

where:

- $F_p$ is the fraction of the pesticide sorbed to particles.
- $F_d$ is the fraction of the pesticide that is dissolved.
- $K_d$ is the pesticide partition coefficient (m³/g).
- $conc_{\text{sed}}$ is the suspended sediment concentration (g/m³).

SWAT+ calculates the partition coefficient from the pesticide's adsorption coefficient for organic carbon and the organic carbon content of the channel sediment:

$$K_d = 10^{-6} \cdot K_{oc} \cdot \frac{orgC_{\text{sed}}}{100} \qquad \text{7:4.1.3}$$

where:

- $K_d$ is the pesticide partition coefficient (m³/g).
- $K_{oc}$ is the adsorption coefficient for organic carbon (L/kg).
- $orgC_{\text{sed}}$ is the organic carbon content of the channel sediment (%).

SWAT 2009 instead used an entered partition coefficient, or one estimated from the octanol-water partition coefficient, which could in turn be estimated from the solubility of the pesticide (Chapra, 1997). Those estimates are given in the theory report cited below.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Dissolved fraction | 7:4.1.1 | Direct. |
| Particulate fraction | 7:4.1.2 | Direct. |
| Partition coefficient | 7:4.1.3 | Calculated from organic carbon; replaces the SWAT 2009 estimates. |

When the channel holds enough water, [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L94-L106) calculates the fractions for each pesticide:

[ch_rtpest.f90#L94-L106](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L94-L106)

```fortran
          sedcon = ht1%sed / wtrin * 1.e6

          !! set kd
          kd = pestdb(jpst)%koc * sd_ch(jrch)%carbon / 100.

          !! calculate fraction of soluble and sorbed pesticide
          !! BUG FIX
          !! kd is in mL/g (=L/kg), sedcon in mg/L (=g/m3)
          !! Product kd*sedcon has units (L/kg)*(mg/L) = mg/kg, NOT dimensionless.
          !! Need 1.e-6 to convert to (m3/g)*(g/m3) = dimensionless.
          !frsol = 1. / (1. + kd * sedcon)                  !! ORIGINAL (wrong units)
          frsol = 1. / (1. + kd * sedcon * 1.e-6)           !! CORRECTED
          frsrb = 1. - frsol
```

The sediment concentration is the incoming sediment load divided by the inflow and stored water volumes. With no incoming sediment, all of the pesticide is dissolved.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $F_d$, $F_p$ | `frsol`, `frsrb` | Calculated above |
| $conc_{\text{sed}}$ | `sedcon` | Incoming sediment over `wtrin` (inflow plus storage) |
| $K_d$ | `kd * 1.e-6` | `kd` is in L/kg |
| $K_{oc}$ | `pestdb(jpst)%koc` | [soil_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) |
| $orgC_{\text{sed}}$ | `sd_ch(jrch)%carbon` | [carbon](../../../../introduction-1/channels/hyd-sed-lte.cha/carbon.md) |

### Changes from SWAT 2009

- The partition coefficient comes from [soil_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) and channel sediment [carbon](../../../../introduction-1/channels/hyd-sed-lte.cha/carbon.md) instead of the channel input CHPST_KOC (.swq).

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.1.1, equations 7:4.1.1–7:4.1.5, pp. 494–495. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=522)
