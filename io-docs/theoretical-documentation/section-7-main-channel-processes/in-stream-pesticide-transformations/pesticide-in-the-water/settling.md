# Settling

Pesticide sorbed to suspended sediment can settle out of the water into the active sediment layer on the streambed. The amount that settles depends on the particulate amount, the settling velocity, the water depth, and the time the water spends in the channel:

$$pst_{\text{stl,wtr}} = \frac{v_s}{depth}\,F_p\,pst_{\text{rchwtr}}\,TT \qquad \text{7:4.1.12}$$

where:

- $pst_{\text{stl,wtr}}$ is the pesticide moved from the water to the sediment by settling (mg).
- $v_s$ is the pesticide settling velocity (m/day).
- $depth$ is the depth of water in the channel (m).
- $F_p$ is the fraction of the pesticide sorbed to particles.
- $pst_{\text{rchwtr}}$ is the pesticide in the water before settling (mg).
- $TT$ is the flow travel time in the channel (days).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Settling loss | 7:4.1.12 | Direct, limited to the particulate amount. |

After degradation and volatilization, [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L153-L160) moves the settled amount to the sediment:

[ch_rtpest.f90#L153-L160](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L153-L160)

```fortran
          chpst%pest(ipest)%settle = pestdb(jpst)%aq_settle * frsrb * chpstmass * tday / depth
          if (chpst%pest(ipest)%settle >  frsrb * chpstmass) then
            chpst%pest(ipest)%settle = frsrb * chpstmass
            chpstmass = chpstmass - chpst%pest(ipest)%settle
          else
            chpstmass = chpstmass - chpst%pest(ipest)%settle
          end if
          sedpstmass = sedpstmass + chpst%pest(ipest)%settle
```

The amount settled cannot exceed the particulate amount. The depth is the flow depth, [set to at least 0.01 m](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L49-L53).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{stl,wtr}}$ | `chpst%pest(ipest)%settle` | Removed from the water and added to the sediment |
| $v_s$ | `pestdb(jpst)%aq_settle` | [aq_settle](../../../../introduction-1/databases/pesticide.pes/aq_settle.md) |
| $depth$ | `depth` | Flow depth from the channel rating curve |
| $F_p$ | `frsrb` | [Solid-liquid partitioning](solid-liquid-partitioning.md) |
| $pst_{\text{rchwtr}}$ | `chpstmass` | Water pesticide after degradation and volatilization |
| $TT$ | `tday` | Travel time in days, at most 1 |

### Changes from SWAT 2009

- The settling equation is unchanged.
- The settling velocity is set for each pesticide in pesticide.pes instead of the channel input CHPST_STL (.swq).

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.1.4, equation 7:4.1.12, p. 497. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=525)
