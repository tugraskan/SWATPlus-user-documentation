# Resuspension

Pesticide stored in the active benthic sediment layer can re-enter the overlying stream water column via sediment resuspension. Resuspension mass transfer scales benthic pesticide mass ($pst_{\text{rchsed}}$, in $\text{mg pst}$) by the resuspension velocity $v_r$ ($\text{m/day}$), flow travel time $TT$ ($\text{days}$), and channel flow depth $depth$ ($\text{m}$):

$$
pst_{\text{rsp,wtr}} = \frac{v_r}{depth}\,pst_{\text{rchsed}}\,TT \qquad \text{7:4.2.4}
$$

where:

- $pst_{\text{rsp,wtr}}$ is pesticide mass removed from benthic sediment and added to the stream water column ($\text{mg pst}$).
- $v_r$ is the resuspension velocity ($\text{m/day}$).
- $depth$ is the flow depth ($\text{m}$).
- $pst_{\text{rchsed}}$ is the pesticide mass in the bed layer ($\text{mg pst}$).
- $TT$ is the travel time ($\text{days}$).

 Resuspended mass is capped at available benthic pesticide storage.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.2.4 Resuspension | $pst_{\text{rsp,wtr}} = \frac{v_r}{depth}\,pst_{\text{rchsed}}\,TT$ | **Direct**. Limited to the bed mass and added to the water layer. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L162-L170) |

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Resuspension velocity $v_r$ (m/day) | `pestdb(jpst)%aq_resus` | [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) in `pesticide.pes` |
| Resuspended mass $pst_{\text{rsp,wtr}}$ (mg) | `chpst%pest(ipest)%resus` | Calculated |
| Bed-layer mass $pst_{\text{rchsed}}$ (mg) | `sedpstmass` | Current value after the preceding processes |
| Travel time $TT$ (days) | `tday` | Rating-curve travel time, at most one day |
| Flow depth $depth$ (m) | `depth` | Rating curve, at least 0.01 m |

### Changes from SWAT 2009

SWAT+ keeps the resuspension equation. It reads the velocity for each compound instead of each reach.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.2.3, Eq. 7:4.2.10 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
