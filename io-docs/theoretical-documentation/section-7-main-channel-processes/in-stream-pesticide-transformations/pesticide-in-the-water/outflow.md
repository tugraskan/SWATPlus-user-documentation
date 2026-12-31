# Outflow

Pesticide left in the water layer is carried downstream with the outflow. The dissolved and particulate amounts leaving the channel are:

$$pst_{\text{sol,o}} = Q\,\frac{F_d\,pst_{\text{rchwtr}}}{V} \qquad \text{7:4.1.13}$$

where:

- $pst_{\text{sol,o}}$ is the dissolved pesticide leaving in the outflow (mg).
- $Q$ is the outflow volume for the day (m³).
- $F_d$ is the fraction of the pesticide that is dissolved.
- $pst_{\text{rchwtr}}$ is the pesticide in the water before outflow (mg).
- $V$ is the volume of water in the channel, counting the outflow and the water that remains (m³).

$$pst_{\text{sorb,o}} = Q\,\frac{F_p\,pst_{\text{rchwtr}}}{V} \qquad \text{7:4.1.14}$$

where:

- $pst_{\text{sorb,o}}$ is the particulate pesticide leaving in the outflow (mg).
- $Q$ is the outflow volume for the day (m³).
- $F_p$ is the fraction of the pesticide sorbed to particles.
- $pst_{\text{rchwtr}}$ is the pesticide in the water before outflow (mg).
- $V$ is the volume of water in the channel, counting the outflow and the water that remains (m³).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Dissolved outflow | 7:4.1.13 | Transformed. The total outflow is calculated first and then split for output. |
| Particulate outflow | 7:4.1.14 | Transformed. The total outflow is calculated first and then split for output. |

[ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L247-L250) divides the water pesticide between the outflow and channel storage:

[ch_rtpest.f90#L247-L250](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L247-L250)

```fortran
        rto_out = ht2%flo / (1.e-6 + ht2%flo + ch_stor(jrch)%flo)
        rto_out = Min (1., rto_out)
        hcs2%pest(ipest) = rto_out * chpstmass
        ch_water(jrch)%pest(ipest) = (1. - rto_out) * chpstmass
```

For the output files, [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L447-L457) splits the outflow into its two parts:

[sd_channel_control3.f90#L447-L457](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L447-L457)

```fortran
        if (ht1%flo + ch_stor(isdch)%flo > 1.e-6 .and. ht1%sed > 1.e-12) then
          frsol = 1. / (1. + pestdb(cs_db%pest_num(ipest))%koc                       &
                  * sd_ch(ich)%carbon / 100.                                           &
                  * (ht1%sed / (ht1%flo + ch_stor(isdch)%flo) * 1.e6) * 1.e-6)
          frsrb = 1. - frsol
        else
          frsol = 1.
          frsrb = 0.
        end if
        chpst_d(isdch)%pest(ipest)%sol_out = frsol * obcs(icmd)%hd(1)%pest(ipest)
        chpst_d(isdch)%pest(ipest)%sor_out = frsrb * obcs(icmd)%hd(1)%pest(ipest)
```

The pesticide routine [runs only when the channel has inflow](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L193). On a day without inflow, any water released from storage carries no pesticide, and the pesticide stays in the channel.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{sol,o}}$, $pst_{\text{sorb,o}}$ | `chpst_d(isdch)%pest(ipest)%sol_out`, `%sor_out` | Shares of `hcs2%pest(ipest)`, the total outflow |
| $Q$ | `ht2%flo` | Routed outflow volume |
| $V$ | `ht2%flo + ch_stor(jrch)%flo` | Outflow plus stored water; 10⁻⁶ m³ is added to avoid division by zero |
| $F_d$, $F_p$ | `frsol`, `frsrb` | [Solid-liquid partitioning](solid-liquid-partitioning.md), recalculated for output |
| $pst_{\text{rchwtr}}$ | `chpstmass` | Water pesticide after all other water processes |

### Changes from SWAT 2009

- Dissolved and particulate pesticide are routed together as one amount and separated only for output.
- The water volume is taken as the outflow plus the water remaining in the channel.

### Related literature

- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.1.5, equations 7:4.1.13–7:4.1.14, p. 497. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=525)
