# Resuspension

Pesticide stored in the active benthic sediment layer can re-enter the overlying stream water column via sediment resuspension. Resuspension mass transfer scales benthic pesticide mass ($pst_{\text{rchsed}}$, in $\text{mg pst}$) by the resuspension velocity $v_r$ ($\text{m/day}$), flow travel time $TT$ ($\text{days}$), and channel flow depth $depth$ ($\text{m}$):

$$pst_{\text{rsp,wtr}} = \frac{v_r}{depth}\,pst_{\text{rchsed}}\,TT \qquad \text{7:4.2.10}$$

where $pst_{\text{rsp,wtr}}$ is pesticide mass removed from benthic sediment and added to the stream water column ($\text{mg pst}$). Resuspended mass is capped at available benthic pesticide storage so bed pools never become negative.

### Source Code Implementation

**Classification: Direct implementation (`ch_rtpest` reads `aq_resus` from `pesticide.pes`, caps at `sedpstmass`, and transfers resuspended mass to `chpstmass`).**

Pesticide resuspension (`resus`), available bed mass capping, and addition to `chpstmass` execute after settling in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L162-L170):

```fortran
          !! calculate resuspension of pesticide in reach
          chpst%pest(ipest)%resus = pestdb(jpst)%aq_resus * sedpstmass * tday / depth
          if (chpst%pest(ipest)%resus > sedpstmass) then
            chpst%pest(ipest)%resus = sedpstmass
            sedpstmass = 0.
          else
            sedpstmass = sedpstmass - chpst%pest(ipest)%resus
          end if
          chpstmass = chpstmass + chpst%pest(ipest)%resus
```

Table: SWAT+ benthic pesticide resuspension inputs in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $v_r$ ($\text{m/day}$) | `pestdb(jpst)%aq_resus` | Resuspension velocity in [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) (`pesticide.pes`) |
| $TT$, $depth$ | `tday`, `depth` | Flow duration ($\text{d}$) and channel depth ($\text{m}$) |
| $pst_{\text{rsp,wtr}}$ ($\text{mg}$) | `chpst%pest(ipest)%resus` | Deducted from `sedpstmass` and added to `chpstmass` |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.2.3 (Equation 7:4.2.10).

### Changes from SWAT 2009

SWAT+ shifts the resuspension velocity from per-reach `.swq` (`chpst_rsp`) into per-compound `pesticide.pes` (`aq_resus`), keeping Equation 7:4.2.10 unchanged.
