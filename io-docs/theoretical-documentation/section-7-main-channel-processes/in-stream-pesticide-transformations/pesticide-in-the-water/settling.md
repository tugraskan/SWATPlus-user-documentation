# Settling

Particulate pesticide sorbed to suspended sediment can settle out of the stream water column into the active benthic sediment layer. Settling loss scales the sorbed fraction of water-column pesticide ($F_p\,pst_{\text{rchwtr}}$) by the pesticide settling velocity $v_s$ ($\text{m/day}$), flow depth $depth$ ($\text{m}$), and flow travel time $TT$ ($\text{days}$):

$$
pst_{\text{stl,wtr}} = \frac{v_s}{depth}\,F_p\,pst_{\text{rchwtr}}\,TT \qquad \text{7:4.1.7}
$$

where:

- $pst_{\text{stl,wtr}}$ is pesticide mass removed from the water layer and added to benthic sediment by settling ($\text{mg pst}$).
- $v_s$ is the settling velocity ($\text{m/day}$).
- $depth$ is the flow depth ($\text{m}$).
- $F_p$ is the particulate fraction (0–1).
- $pst_{\text{rchwtr}}$ is water-column pesticide mass ($\text{mg pst}$).
- $TT$ is the travel time ($\text{days}$).

Settled pesticide is deducted from water-column storage and added directly to benthic sediment storage.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.1.7 Settling loss | $pst_{\text{stl,wtr}} = \frac{v_s}{depth}\,F_p\,pst_{\text{rchwtr}}\,TT$ | **Direct**. Limited to the particulate mass and added to the bed layer. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L152-L160) |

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Settling velocity $v_s$ (m/day) | `pestdb(jpst)%aq_settle` | [aq\_settle](../../../../introduction-1/databases/pesticide.pes/aq_settle.md) in `pesticide.pes` |
| Settled mass $pst_{\text{stl,wtr}}$ (mg) | `chpst%pest(ipest)%settle` | Calculated |
| Particulate fraction $F_p$ | `frsrb` | [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| Water-layer mass $pst_{\text{rchwtr}}$ (mg) | `chpstmass` | Current value after the preceding processes |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Flow depth $depth$ (m) | `depth` | Rating curve, at least 0.01 m |

### Changes from SWAT 2009

SWAT+ keeps the settling equation. It reads the settling velocity for each compound instead of each reach.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.1.4, Eq. 7:4.1.12 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
