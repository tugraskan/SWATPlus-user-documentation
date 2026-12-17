# Solid-Liquid Partitioning

Pesticides in the stream water column partition dynamically between dissolved and sediment-sorbed phases as a function of the compound's partition coefficient ($K_d$) and the reach suspended sediment concentration ($conc_{\text{sed}}$):

$$F_d = \frac{1}{1 + K_d \cdot conc_{\text{sed}}} \qquad \text{7:4.1.1}$$

$$F_p = \frac{K_d \cdot conc_{\text{sed}}}{1 + K_d \cdot conc_{\text{sed}}} = 1 - F_d \qquad \text{7:4.1.2}$$

where $F_d$ is fraction of total water-column pesticide in the dissolved phase ($0\text{--}1$), $F_p$ is fraction in the particulate phase ($0\text{--}1$), $K_d$ is the pesticide partition coefficient ($\text{m}^3/\text{g}$), and $conc_{\text{sed}}$ is suspended sediment concentration ($\text{g/m}^3$, equivalent to $\text{mg/L}$).

When $K_d$ is not measured directly, Chapra (1997) relates $K_d$ to the octanol-water partition coefficient $K_{ow}$, or estimates $K_{ow}$ from aqueous solubility $pst_{\text{sol}}$ ($\text{mg/L}$) and molecular weight $MW$ ($\text{g/mol}$):

$$K_d = 3.085 \times 10^{-8}\,K_{ow} \qquad \text{7:4.1.3}$$

$$\log(K_{ow}) = 5.00 - 0.670\,\log\!\left(pst'_{\text{sol}}\right) \qquad \text{7:4.1.4}$$

$$pst'_{\text{sol}} = \frac{pst_{\text{sol}}}{MW} \times 10^3 \qquad \text{7:4.1.5}$$

where $pst'_{\text{sol}}$ is molar aqueous solubility ($\mu\text{mol/L}$).

In SWAT+, Equations 7:4.1.3–7:4.1.5 are **not computed** at runtime: SWAT+ derives the linear sorption partition coefficient directly from the compound's organic-carbon partition coefficient ($K_{oc}$) and the channel bed organic carbon percentage ($\text{carbon}/100$), and applies a $10^{-6}$ unit conversion factor in the dissolved fraction so that $K_d$ ($\text{L/kg}$) $\times$ $conc_{\text{sed}}$ ($\text{mg/L}$) is dimensionless.

### Source Code Implementation

**Classification: Modified implementation (`ch_rtpest` computes `kd = koc * carbon / 100.` instead of `7:4.1.3`–`7:4.1.5` and corrects `kd * sedcon * 1.e-6` unit scaling).**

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

Table: SWAT+ water-column partitioning inputs in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Organic-carbon $K_{oc}$ ($\text{mL/g}$ = $\text{L/kg}$) | `pestdb(jpst)%koc` | Adsorption coefficient in [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) (`pesticide.pes`) |
| Channel bed organic carbon ($\%$) | `sd_ch(jrch)%carbon` | Organic carbon percentage in [carbon](../../../../introduction-1/channels/hyd-sed-lte.cha/carbon.md) (`hyd-sed-lte.cha`) |
| Suspended sediment conc. ($\text{mg/L}$) | `sedcon = ht1%sed / wtrin * 1.e6` | Inflow sediment load over total reach water volume |
| $F_d$, $F_p$ ($0\text{--}1$) | `frsol`, `frsrb = 1. - frsol` | Dimensionless aqueous fractions with `1.e-6` unit fix |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling* (empirical $K_{ow}$–$K_d$ correlations, Equations 7:4.1.3–7:4.1.5).
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.1.1 (Equations 7:4.1.1–7:4.1.5).

### Changes from SWAT 2009

SWAT+ computes linear $K_d$ from `pestdb%koc * sd_ch%carbon / 100.` (`pesticide.pes` and `hyd-sed-lte.cha`) instead of channel-specific `chpst_koc`, and fixes the legacy missing `1.e-6` unit conversion on `kd * sedcon`.
