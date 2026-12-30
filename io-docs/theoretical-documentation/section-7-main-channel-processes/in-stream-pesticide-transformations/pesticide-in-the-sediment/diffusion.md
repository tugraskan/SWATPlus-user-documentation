# Diffusion

Dissolved pesticide moves between the stream water and the pore water of the active sediment layer by diffusion. The amount transferred is:

$$pst_{\text{dif}} = \frac{v_d}{depth}\,\left(F_{d,\text{sed}}\,pst_{\text{rchsed}} - F_d\,pst_{\text{rchwtr}}\right)\,TT \qquad \text{7:4.2.11}$$

where:

- $pst_{\text{dif}}$ is the pesticide transferred between sediment and water (mg). A positive value moves pesticide into the water, and a negative value moves it into the sediment.
- $v_d$ is the diffusive mixing velocity (m/day).
- $depth$ is the depth of water in the channel (m).
- $F_{d,\text{sed}}$ is the fraction of the sediment pesticide that is dissolved.
- $pst_{\text{rchsed}}$ is the pesticide in the sediment (mg).
- $F_d$ is the fraction of the water pesticide that is dissolved.
- $pst_{\text{rchwtr}}$ is the pesticide in the water (mg).
- $TT$ is the flow travel time in the channel (days).

The diffusive mixing velocity is estimated from the porosity of the sediment and the molecular weight of the pesticide (Chapra, 1997):

$$v_d = \frac{69.35}{365}\,\phi\,MW^{-2/3} \qquad \text{7:4.2.12}$$

where:

- $v_d$ is the diffusive mixing velocity (m/day).
- $\phi$ is the porosity of the sediment.
- $MW$ is the molecular weight of the pesticide (g/mol).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Diffusive exchange | 7:4.2.11 | Direct, limited to the pesticide in the layer it leaves. |
| Mixing velocity | 7:4.2.12 | Direct, with the exponent written as -0.6666. |

The mixing velocity is calculated once for each channel and pesticide when the channels are set up, in [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L268):

[sd_hydsed_init.f90#L268](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L268)

```fortran
          sd_ch(ich)%aq_mix(ipest) = pestdb(ipest_db)%mol_wt ** (-.6666) * (1. - sd_ch(ich)%ch_bd / 2.65) * (69.35 / 365)
```

On each day with inflow, [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L173-L190) moves the pesticide:

[ch_rtpest.f90#L173-L190](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L173-L190)

```fortran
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

As in equation 7:4.2.11, both pesticide masses are divided by the water depth; the thickness of the sediment layer does not enter.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{dif}}$ | `chpst%pest(ipest)%difus` | Calculated above |
| $v_d$ | `sd_ch(jrch)%aq_mix(ipest)` | Calculated at channel setup |
| $depth$ | `depth` | Flow depth, at least 0.01 m |
| $F_{d,\text{sed}}$ | `fd2` | [Partitioning in the sediment](solid-liquid-partitioning.md) |
| $F_d$ | `frsol` | [Partitioning in the water](../pesticide-in-the-water/solid-liquid-partitioning.md) |
| $pst_{\text{rchsed}}$, $pst_{\text{rchwtr}}$ | `sedpstmass`, `chpstmass` | Masses after resuspension |
| $TT$ | `tday` | Travel time in days, at most 1 |
| $\phi$ | `1. - sd_ch(ich)%ch_bd / 2.65` | [dry_bd](../../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) |
| $MW$ | `pestdb(ipest_db)%mol_wt` | [mol_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **No lower limit on molecular weight:** [`sd_hydsed_init.f90#L268`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L268) gives an unusable velocity for a value of zero or less; enter a positive molecular weight for every simulated pesticide (from source reading).

</details>

### Changes from SWAT 2009

- The equations are unchanged.
- The mixing velocity is calculated by the model instead of entered as the channel input CHPST_MIX (.swq).

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.2.4, equations 7:4.2.11–7:4.2.12, pp. 500–501. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=528)
