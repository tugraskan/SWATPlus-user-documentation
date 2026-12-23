# Diffusion

Dissolved pesticide exchanges bidirectionally between the water column and active benthic sediment pore water by diffusive mixing, moving down the dissolved-phase gradient:

$$pst_{\text{dif}} = \left|\frac{v_d}{depth}\,\left(F_{d,\text{sed}}\,pst_{\text{rchsed}} - F_d\,pst_{\text{rchwtr}}\right)\,TT\right| \qquad \text{7:4.2.11}$$

where $pst_{\text{dif}}$ is pesticide mass transferred between water and sediment ($\text{mg pst}$), $v_d$ is the diffusive mixing velocity ($\text{m/day}$), $depth$ is flow depth ($\text{m}$), $F_{d,\text{sed}}$ and $F_d$ are dissolved fractions in sediment and water, $pst_{\text{rchsed}}$ and $pst_{\text{rchwtr}}$ are bed sediment and water pesticide masses ($\text{mg pst}$), and $TT$ is flow duration ($\text{days}$). Transfer proceeds from sediment to water when $F_{d,\text{sed}}\,pst_{\text{rchsed}} > F_d\,pst_{\text{rchwtr}}$ and from water to sediment otherwise.

Following Chapra (1997), SWAT+ computes diffusive mixing velocity $v_d$ ($\text{m/day}$) at channel initialization from sediment porosity $\phi$ and pesticide molecular weight $MW$ ($\text{g/mol}$):

$$v_d = \frac{69.35}{365}\,\phi\,MW^{-2/3} \qquad \text{7:4.2.12}$$

### Source Code Implementation

**Classification: Direct implementation (`sd_hydsed_init` evaluates Equation 7:4.2.12 into `aq_mix` and `ch_rtpest` computes signed Equation 7:4.2.11 bounded by source-layer mass).**

Channel-by-channel mixing velocity $v_d$ (`aq_mix`, Equation 7:4.2.12 with `mol_wt ** (-0.6666)` and porosity `1. - ch_bd / 2.65`) is initialized in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L268):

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

Table: SWAT+ pesticide diffusion variables in `sd_hydsed_init` and `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Molecular weight $MW$ ($\text{g/mol}$) | `pestdb(ipest_db)%mol_wt` | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` (drives `aq_mix`) |
| Bed dry bulk density $\rho_b$ | `sd_ch(ich)%ch_bd` | [dry\_bd](../../../../introduction-1/channels/hyd-sed-lte.cha/dry_bd.md) in `hyd-sed-lte.cha` (`por = 1 - ch_bd / 2.65`) |
| Diffusive velocity $v_d$ ($\text{m/day}$) | `sd_ch(ich)%aq_mix(ipest)` | Computed in `sd_hydsed_init` (Equation 7:4.2.12) |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling* (benthic diffusive velocity, Equation 7:4.2.12).
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.2.4 (Equations 7:4.2.11–7:4.2.12).

### Changes from SWAT 2009

SWAT+ evaluates Equation 7:4.2.12 at channel setup (`sd_hydsed_init`) using reach bed porosity `1. - ch_bd / 2.65` and compound `mol_wt` rather than taking a manual `.swq` mixing velocity (`chpst_mix`), and retains bidirectional signed mass transfer in `ch_rtpest`.
