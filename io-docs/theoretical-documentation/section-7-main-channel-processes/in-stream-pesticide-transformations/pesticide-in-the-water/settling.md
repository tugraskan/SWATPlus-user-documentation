# Settling

Particulate pesticide sorbed to suspended sediment can settle out of the stream water column into the active benthic sediment layer. Settling loss scales the sorbed fraction of water-column pesticide ($F_p\,pst_{\text{rchwtr}}$) by the pesticide settling velocity $v_s$ ($\text{m/day}$), flow depth $depth$ ($\text{m}$), and flow travel time $TT$ ($\text{days}$):

$$pst_{\text{stl,wtr}} = \frac{v_s}{depth}\,F_p\,pst_{\text{rchwtr}}\,TT \qquad \text{7:4.1.12}$$

where $pst_{\text{stl,wtr}}$ is pesticide mass removed from the water layer and added to benthic sediment by settling ($\text{mg pst}$), $F_p$ is the particulate fraction ($0\text{--}1$), and $pst_{\text{rchwtr}}$ is water-column pesticide mass ($\text{mg pst}$). Settled pesticide is deducted from water-column storage and added directly to benthic sediment storage.

### Source Code Implementation

**Classification: Direct implementation (`ch_rtpest` reads `aq_settle` from `pesticide.pes`, caps at particulate `frsrb * chpstmass`, and transfers settled mass to `sedpstmass`).**

Particulate pesticide settling (`settle`) and transfer from `chpstmass` to `sedpstmass` execute in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L152-L160):

```fortran
          !! calculate amount of pesticide removed from reach by settling
          chpst%pest(ipest)%settle = pestdb(jpst)%aq_settle * frsrb * chpstmass * tday / depth
          if (chpst%pest(ipest)%settle >  frsrb * chpstmass) then
            chpst%pest(ipest)%settle = frsrb * chpstmass
            chpstmass = chpstmass - chpst%pest(ipest)%settle
          else
            chpstmass = chpstmass - chpst%pest(ipest)%settle
          end if
          sedpstmass = sedpstmass + chpst%pest(ipest)%settle
```

Table: SWAT+ pesticide settling inputs in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $v_s$ ($\text{m/day}$) | `pestdb(jpst)%aq_settle` | Aqueous settling velocity in [aq\_settle](../../../../introduction-1/databases/pesticide.pes/aq_settle.md) (`pesticide.pes`) |
| $F_p$, $TT$, $depth$ | `frsrb`, `tday`, `depth` | Particulate fraction (`1 - frsol`), flow duration ($\text{d}$), and depth ($\text{m}$) |
| $pst_{\text{stl,wtr}}$ ($\text{mg}$) | `chpst%pest(ipest)%settle` | Removed from `chpstmass` and added to `sedpstmass` |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.1.4 (Equation 7:4.1.12).

### Changes from SWAT 2009

SWAT+ moves settling velocity from per-reach `.swq` (`chpst_stl`) into per-compound `pesticide.pes` (`aq_settle`) and caps settling at post-degradation/post-volatilization particulate pesticide `frsrb * chpstmass`.
