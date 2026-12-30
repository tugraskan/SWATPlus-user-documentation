# Resuspension

Pesticide stored in the active sediment layer can return to the stream water when sediment is resuspended. The amount depends on the sediment pesticide, the resuspension velocity, the water depth, and the time the water spends in the channel:

$$pst_{\text{rsp,wtr}} = \frac{v_r}{depth}\,pst_{\text{rchsed}}\,TT \qquad \text{7:4.2.10}$$

where:

- $pst_{\text{rsp,wtr}}$ is the pesticide moved from the sediment to the water by resuspension (mg).
- $v_r$ is the resuspension velocity (m/day).
- $depth$ is the depth of water in the channel (m).
- $pst_{\text{rchsed}}$ is the pesticide in the sediment before resuspension (mg).
- $TT$ is the flow travel time in the channel (days).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Resuspension | 7:4.2.10 | Direct, limited to the pesticide in the sediment. |

After settling, [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L163-L170) moves the resuspended amount back to the water:

[ch_rtpest.f90#L163-L170](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L163-L170)

```fortran
          chpst%pest(ipest)%resus = pestdb(jpst)%aq_resus * sedpstmass * tday / depth
          if (chpst%pest(ipest)%resus > sedpstmass) then
            chpst%pest(ipest)%resus = sedpstmass
            sedpstmass = 0.
          else
            sedpstmass = sedpstmass - chpst%pest(ipest)%resus
          end if
          chpstmass = chpstmass + chpst%pest(ipest)%resus
```

The amount cannot exceed the pesticide in the sediment. The depth is the flow depth, [set to at least 0.01 m](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L49-L53).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{rsp,wtr}}$ | `chpst%pest(ipest)%resus` | Removed from the sediment and added to the water |
| $v_r$ | `pestdb(jpst)%aq_resus` | [aq_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) |
| $depth$ | `depth` | Flow depth from the channel rating curve |
| $pst_{\text{rchsed}}$ | `sedpstmass` | Sediment pesticide after settling is added |
| $TT$ | `tday` | Travel time in days, at most 1 |

### Changes from SWAT 2009

- The resuspension equation is unchanged.
- The resuspension velocity is set for each pesticide in pesticide.pes instead of the channel input CHPST_RSP (.swq).

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.2.3, equation 7:4.2.10, p. 500. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=528)
