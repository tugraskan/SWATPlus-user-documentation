# Diffusion

Dissolved pesticide exchanges bidirectionally between the water column and active benthic sediment pore water by diffusive mixing, moving down the dissolved-phase gradient:

$$
pst_{\text{dif}} = \left|\frac{v_d}{depth}\,\left(F_{d,\text{sed}}\,pst_{\text{rchsed}} - F_d\,pst_{\text{rchwtr}}\right)\,TT\right| \qquad \text{7:4.2.5}
$$

where:

- $pst_{\text{dif}}$ is pesticide mass transferred between water and sediment ($\text{mg pst}$).
- $v_d$ is the diffusive mixing velocity ($\text{m/day}$).
- $depth$ is flow depth ($\text{m}$).
- $F_{d,\text{sed}}$ and $F_d$ are dissolved fractions in sediment and water.
- $pst_{\text{rchsed}}$ and $pst_{\text{rchwtr}}$ are bed sediment and water pesticide masses ($\text{mg pst}$).
- $TT$ is flow duration ($\text{days}$).

Transfer proceeds from sediment to water when $F_{d,\text{sed}}\,pst_{\text{rchsed}} > F_d\,pst_{\text{rchwtr}}$ and from water to sediment otherwise.

Following Chapra (1997), SWAT+ computes diffusive mixing velocity $v_d$ ($\text{m/day}$) at channel initialization from sediment porosity $\phi$ and pesticide molecular weight $MW$ ($\text{g/mol}$):

$$
v_d = \frac{69.35}{365}\,\phi\,MW^{-2/3} \qquad \text{7:4.2.6}
$$

where:

- $v_d$ is the diffusive mixing velocity ($\text{m/day}$).
- $\phi$ is the porosity of the bed sediment (dimensionless).
- $MW$ is the molecular weight of the compound (g/mol).

Smaller molecules diffuse faster, and a more porous bed offers more area for exchange. The constant 69.35 gives a velocity in meters per year, and the divisor of 365 converts it to meters per day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.2.5 Diffusive exchange | $pst_{\text{dif}} = \left\vert \frac{v_d}{depth}\,\left(F_{d,\text{sed}}\,pst_{\text{rchsed}} - F_d\,pst_{\text{rchwtr}}\right)\,TT\right\vert $ | **Direct**. A positive value moves pesticide from the bed to the water. The transfer is limited to the mass in the source layer. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L172-L190) |
| 7:4.2.6 Diffusive mixing velocity | $v_d = \frac{69.35}{365}\,\phi\,MW^{-2/3}$ | **Direct**. Calculated once for each reach and compound. The exponent is -0.6666. [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L268) |

Channel-by-channel mixing velocity $v_d$ (`aq_mix`, Equation 7:4.2.6 with `mol_wt ** (-0.6666)` and porosity `1. - ch_bd / 2.65`) is initialized in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L268):

```fortran
          sd_ch(ich)%aq_mix(ipest) = pestdb(ipest_db)%mol_wt ** (-.6666) * (1. - sd_ch(ich)%ch_bd / 2.65) * (69.35 / 365)
```

Signed diffusive exchange (`difus`, positive from sediment to water and negative from water to sediment) and source-pool clamping execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L172-L190):

```fortran
          !! calculate diffusion of pesticide between reach and sediment
          chpst%pest(ipest)%difus = sd_ch(jrch)%aq_mix(ipest) * (fd2 * sedpstmass - frsol * chpstmass) * tday / depth
          if (chpst%pest(ipest)%difus > 0.) then
            if (chpst%pest(ipest)%difus > sedpstmass) then
              chpst%pest(ipest)%difus = sedpstmass
              sedpstmass = 0.
            else
              sedpstmass = sedpstmass - Abs(chpst%pest(ipest)%difus)
            end if
            chpstmass = chpstmass + Abs(chpst%pest(ipest)%difus)
          else
            if (Abs(chpst%pest(ipest)%difus) > chpstmass) then
              chpst%pest(ipest)%difus = -chpstmass
              chpstmass = 0.
            else
              chpstmass = chpstmass - Abs(chpst%pest(ipest)%difus)
            end if
            sedpstmass = sedpstmass + Abs(chpst%pest(ipest)%difus)
          end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Exchanged mass $pst_{\text{dif}}$ (mg) | `chpst%pest(ipest)%difus` | Calculated with a sign |
| Mixing velocity $v_d$ (m/day) | `sd_ch(jrch)%aq_mix(ipest)` | Calculated at initialization |
| Dissolved fraction $F_{d,\text{sed}}$ | `fd2` | [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| Dissolved fraction $F_d$ | `frsol` | [Solid-Liquid Partitioning](../pesticide-in-the-water/solid-liquid-partitioning.md) |
| Porosity $\phi$ | `1. - sd_ch(ich)%ch_bd / 2.65` | [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| Molecular weight $MW$ (g/mol) | `pestdb(jpst)%mol_wt` | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` |
| Water-layer mass $pst_{\text{rchwtr}}$ (mg) | `chpstmass` | Current value after the preceding processes |
| Bed-layer mass $pst_{\text{rchsed}}$ (mg) | `sedpstmass` | Current value after the preceding processes |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Flow depth $depth$ (m) | `depth` | Rating curve, at least 0.01 m |

### Changes from SWAT 2009

SWAT 2009 read the mixing velocity for each reach and gave the same relationship for estimating it. SWAT+ calculates the velocity from the bed porosity and the molecular weight of the compound.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.2.4, Eq. 7:4.2.11–7:4.2.12 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
