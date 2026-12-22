# Solid-Liquid Partitioning

Pesticides in the stream water column partition dynamically between dissolved and sediment-sorbed phases as a function of the compound's partition coefficient ($K_d$) and the reach suspended sediment concentration ($conc_{\text{sed}}$):

$$
F_d = \frac{1}{1 + K_d \cdot conc_{\text{sed}}} \qquad \text{7:4.1.1}
$$

where:

- $F_d$ is fraction of total water-column pesticide in the dissolved phase ($0\text{--}1$).
- $K_d$ is the pesticide partition coefficient ($\text{m}^3/\text{g}$).
- $conc_{\text{sed}}$ is suspended sediment concentration ($\text{g/m}^3$).

$$
F_p = \frac{K_d \cdot conc_{\text{sed}}}{1 + K_d \cdot conc_{\text{sed}}} = 1 - F_d \qquad \text{7:4.1.2}
$$

where:

- $F_p$ is fraction in the particulate phase ($0\text{--}1$).
- $K_d$ is the pesticide partition coefficient ($\text{m}^3/\text{g}$).
- $conc_{\text{sed}}$ is suspended sediment concentration ($\text{g/m}^3$).
- $F_d$ is fraction of total water-column pesticide in the dissolved phase ($0\text{--}1$).

Sorption to organic carbon controls the partition coefficient. SWAT+ therefore scales the organic-carbon partition coefficient of the compound by the organic carbon content of the channel sediment:

$$
K_d = 10^{-6}\,K_{oc}\,\frac{orgC_{\text{ch}}}{100} \qquad \text{7:4.1.3}
$$

where:

- $K_d$ is the pesticide partition coefficient ($\text{m}^3/\text{g}$).
- $K_{oc}$ is the organic-carbon partition coefficient of the compound (L/kg).
- $orgC_{\text{ch}}$ is the organic carbon content of the channel sediment (%).

The factor $10^{-6}$ converts liters per kilogram to cubic meters per gram. Where $K_{oc}$ is unknown, correlations with the octanol-water partition coefficient or with aqueous solubility can guide its choice (Chapra, 1997).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.1.1 Dissolved fraction | $F_d = \frac{1}{1 + K_d \cdot conc_{\text{sed}}}$ | **Direct**. The unit factor is applied here. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L105) |
| 7:4.1.2 Particulate fraction | $F_p = \frac{K_d \cdot conc_{\text{sed}}}{1 + K_d \cdot conc_{\text{sed}}} = 1 - F_d$ | **Direct**. Computed as the remainder. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L106) |
| 7:4.1.3 Partition coefficient | $K_d = 10^{-6}\,K_{oc}\,\frac{orgC_{\text{ch}}}{100}$ | **Modified**. Computed from organic carbon. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L96-L97) |
| Correlation with octanol-water partitioning | Not an equation | **Not implemented**. No partition coefficient is estimated from solubility or molecular weight. |

Suspended sediment concentration (`sedcon`), organic-carbon partitioning `kd`, dissolved fraction `frsol` (Equation 7:4.1.1 with $10^{-6}$ scaling), and particulate fraction `frsrb` (Equation 7:4.1.2) execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L92-L106):

```fortran
        if (wtrin / 86400. > 1.e-9) then
          !! calculate sediment concentration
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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Fractions $F_d$, $F_p$ | `frsol`, `frsrb` | Calculated |
| Partition coefficient $K_d$ | `kd`, `kd * 1.e-6` | L/kg in the code; the unit factor enters with the sediment concentration |
| Sediment concentration $conc_{\text{sed}}$ ($\text{g/m}^3$) | `sedcon` | Incoming sediment divided by the reach water volume |
| Organic-carbon coefficient $K_{oc}$ (L/kg) | `pestdb(jpst)%koc` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| Organic carbon $orgC_{\text{ch}}$ (%) | `sd_ch(jrch)%carbon` | [carbon](../../../../introduction-1/channels/hyd-sed-lte.cha/carbon.md) in `hyd-sed-lte.cha` |

### Changes from SWAT 2009

SWAT 2009 read a partition coefficient for each reach and gave correlations with the octanol-water partition coefficient for estimating it (equations 7:4.1.3 to 7:4.1.5). SWAT+ calculates the coefficient from the organic-carbon coefficient of the compound and the carbon content of the channel.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.1.1, Eq. 7:4.1.1–7:4.1.5 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
