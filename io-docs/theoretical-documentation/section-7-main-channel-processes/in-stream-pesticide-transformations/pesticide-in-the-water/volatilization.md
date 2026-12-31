# Volatilization

Dissolved pesticide can leave stream water as a gas across the water surface. The loss depends on the dissolved amount, the volatilization mass-transfer velocity, the water depth, and the time the water spends in the channel:

$$pst_{\text{vol,wtr}} = \frac{v_v}{depth}\,F_d\,pst_{\text{rchwtr}}\,TT \qquad \text{7:4.1.4}$$

where:

- $pst_{\text{vol,wtr}}$ is the pesticide removed by volatilization (mg).
- $v_v$ is the volatilization mass-transfer velocity (m/day).
- $depth$ is the depth of water in the channel (m).
- $F_d$ is the fraction of the pesticide that is dissolved.
- $pst_{\text{rchwtr}}$ is the pesticide in the water before volatilization (mg).
- $TT$ is the flow travel time in the channel (days).

The user supplies the mass-transfer velocity for each pesticide. SWAT 2009 described how it can be estimated from two-film resistance theory (Whitman, 1923; Lewis and Whitman, 1924). The estimate uses Henry's law constant, the temperature, and transfer velocities for the liquid and gas films. Those film velocities depend on molecular diffusivity and on how quickly the water surface is renewed, which increases with flow velocity and decreases with depth (Chapra, 1997). The equations are given in the theory report cited below.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Volatilization loss | 7:4.1.4 | Direct, limited to the dissolved amount. |

After degradation, [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L144-L150) removes the volatilized amount:

[ch_rtpest.f90#L144-L150](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L144-L150)

```fortran
          chpst%pest(ipest)%volat = pestdb(jpst)%aq_volat * frsol * chpstmass * tday / depth
          if (chpst%pest(ipest)%volat > frsol * chpstmass) then
            chpst%pest(ipest)%volat = frsol * chpstmass
            chpstmass = chpstmass - chpst%pest(ipest)%volat
          else
            chpstmass = chpstmass - chpst%pest(ipest)%volat
          end if
```

The loss cannot exceed the dissolved amount. The depth is the flow depth, [set to at least 0.01 m](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L49-L53).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{vol,wtr}}$ | `chpst%pest(ipest)%volat` | Calculated above |
| $v_v$ | `pestdb(jpst)%aq_volat` | [aq_volat](../../../../introduction-1/databases/pesticide.pes/aq_volat.md) |
| $depth$ | `depth` | Flow depth from the channel rating curve |
| $F_d$ | `frsol` | [Solid-liquid partitioning](solid-liquid-partitioning.md) |
| $pst_{\text{rchwtr}}$ | `chpstmass` | Water pesticide after degradation |
| $TT$ | `tday` | Travel time in days, at most 1 |

### Changes from SWAT 2009

- The loss equation is unchanged.
- The mass-transfer velocity is set for each pesticide in pesticide.pes instead of the channel input CHPST_VOL (.swq).

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Lewis, W. K., and W. G. Whitman. (1924). Principles of gas absorption. *Industrial and Engineering Chemistry*, 16(12), 1215–1220.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.1.3, equations 7:4.1.8–7:4.1.11, pp. 495–497. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=523)
- Whitman, W. G. (1923). The two-film theory of gas adsorption. *Chemical and Metallurgical Engineering*, 29, 146–148.
