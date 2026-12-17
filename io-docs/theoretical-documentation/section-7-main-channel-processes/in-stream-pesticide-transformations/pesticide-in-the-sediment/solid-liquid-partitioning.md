# Solid-Liquid Partitioning

Like the overlying water column, pesticide in the active benthic sediment layer partitions between dissolved pore water and sediment-sorbed solids. The effective bulk solid concentration $conc^*_{\text{sed}}$ ($\text{g/m}^3$), liquid porosity $\phi$, solid volume fraction $1 - \phi$, and particle density $\rho_s$ ($\text{g/m}^3$) are defined from sediment mass $M_{\text{sed}}$ ($\text{g}$) and layer water/solid/total volumes ($V_{\text{wtr}}$, $V_{\text{sed}}$, $V_{\text{tot}}$ in $\text{m}^3$):

$$conc^*_{\text{sed}} = \frac{M_{\text{sed}}}{V_{\text{tot}}} \qquad \text{7:4.2.1}$$

$$\phi = \frac{V_{\text{wtr}}}{V_{\text{tot}}} \qquad \text{7:4.2.2}$$

$$1 - \phi = \frac{V_{\text{sed}}}{V_{\text{tot}}} \qquad \text{7:4.2.3}$$

$$\rho_s = \frac{M_{\text{sed}}}{V_{\text{sed}}} \qquad \text{7:4.2.4}$$

Combining Equations 7:4.2.1–7:4.2.4 gives $conc^*_{\text{sed}} = \left(1 - \phi\right)\rho_s$ (Equation 7:4.2.5):

$$conc^*_{\text{sed}} = \left(1 - \phi\right)\,\rho_s \qquad \text{7:4.2.5}$$

For reference defaults $\phi = 0.5$ and $\rho_s = 2.6 \times 10^6\,\text{g/m}^3$, $conc^*_{\text{sed}} = 1.3 \times 10^6\,\text{g/m}^3$. The dissolved and particulate fractions in benthic sediment ($F_{d,\text{sed}}$, $F_{p,\text{sed}}$) are:

$$F_{d,\text{sed}} = \frac{1}{\phi + \left(1 - \phi\right)\rho_s\,K_d} \qquad \text{7:4.2.6}$$

$$F_{p,\text{sed}} = 1 - F_{d,\text{sed}} \qquad \text{7:4.2.7}$$

where $K_d$ is the pesticide partition coefficient shared with the water column.

In SWAT+, porosity $\phi$ is computed dynamically from channel bed bulk density assuming particle density $2.65\,\text{g/cm}^3$, and the benthic pore-water dissolved fraction is evaluated as $\phi / (\phi + K_d\,\rho_b)$ with consistent bulk-volume units so that $\phi$ appears in the numerator rather than $1$ as written in legacy Equation 7:4.2.6.

### Source Code Implementation

**Classification: Corrected formulation (`ch_rtpest` computes `por = 1. - ch_bd / 2.65` and bulk-volume pore-water fraction `fd2 = por / (por + kd * ch_bd)`).**

Benthic porosity and pore-water fraction (`fd2`, corresponding to $F_{d,\text{sed}}$ with $\phi$ in the numerator) execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L108-L113):

```fortran
          !! Benthic partition: fd2 = pore water fraction in benthic sediment
          !! per unit bulk volume: dissolved = por*cw; sorbed = ch_bd*kd*cw
          !! fd2 = por / (por + kd*ch_bd); kd [cm3/g] * ch_bd [g/cm3] = dimensionless
          por = 1. - sd_ch(jrch)%ch_bd / 2.65
          !fd2 = 1. / (por + kd)                              !! ORIGINAL: numerator=1 and bd=1 assumed (wrong)
          fd2 = por / (por + kd * sd_ch(jrch)%ch_bd)         !! CORRECTED
```

Table: SWAT+ benthic sediment partitioning inputs in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Bed dry bulk density $\rho_b$ ($\text{g/cm}^3$) | `sd_ch(jrch)%ch_bd` | Dry bulk density in [dry\_bd](../../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) (`hyd-sed-lte.cha`) |
| Sediment porosity $\phi$ ($0\text{--}1$) | `por = 1. - ch_bd / 2.65` | Derived assuming particle density $2.65\,\text{g/cm}^3$ |
| Pore-water dissolved fraction | `fd2 = por / (por + kd * ch_bd)` | Corrects bulk-volume scaling of `7:4.2.6` for diffusion |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.2.1 (Equations 7:4.2.1–7:4.2.7).

### Changes from SWAT 2009

SWAT+ computes benthic porosity dynamically from `sd_ch%ch_bd` instead of a constant `0.5`, and replaces the legacy `fd2 = 1. / (por + kd)` formula with dimensionally consistent `por / (por + kd * ch_bd)`.
