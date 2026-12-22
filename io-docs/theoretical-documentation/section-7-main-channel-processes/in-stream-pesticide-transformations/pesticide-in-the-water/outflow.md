# Outflow

Dissolved and particulate pesticide that remains in the water layer leaves the reach with the outflow. The water is assumed to be well mixed, so the outflow carries the same share of the pesticide as of the water:

$$
pst_{\text{o}} = pst_{\text{rchwtr}}\,\frac{Q}{Q + V_{\text{end}}} \qquad \text{7:4.1.8}
$$

where:

- $pst_{\text{o}}$ is the total pesticide mass in the outflow (mg).
- $pst_{\text{rchwtr}}$ is the pesticide mass in the water layer after the other processes (mg).
- $Q$ is the daily outflow volume ($\text{m}^3$).
- $V_{\text{end}}$ is the water volume stored in the main channel at the end of the day ($\text{m}^3$).

The rest of the mass stays in the reach and is available on the next day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:4.1.8 Pesticide outflow | $pst_{\text{o}} = pst_{\text{rchwtr}}\,\frac{Q}{Q + V_{\text{end}}}$ | **Modified**. Dissolved and particulate mass are combined. A volume of $10^{-6}\ \text{m}^3$ is added to the denominator. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L246-L250) |

Downstream pesticide export `hcs2%pest` and retained channel water storage `ch_water%pest` are computed at the end of the pesticide loop in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L246-L250):

```fortran
        !! calculate outflow and storage in water column
        rto_out = ht2%flo / (1.e-6 + ht2%flo + ch_stor(jrch)%flo)
        rto_out = Min (1., rto_out)
        hcs2%pest(ipest) = rto_out * chpstmass
        ch_water(jrch)%pest(ipest) = (1. - rto_out) * chpstmass
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Outflow mass $pst_{\text{o}}$ (mg) | `hcs2%pest(ipest)` | Calculated |
| Water-layer mass $pst_{\text{rchwtr}}$ (mg) | `chpstmass` | Current value after the preceding processes |
| Outflow volume $Q$ ($\text{m}^3$) | `ht2%flo` | Routed outflow of the day |
| Storage $V_{\text{end}}$ ($\text{m}^3$) | `ch_stor(jrch)%flo` | Main-channel storage after routing |

### Changes from SWAT 2009

SWAT 2009 calculated dissolved and particulate outflow separately from the reach volume (equations 7:4.1.13 and 7:4.1.14). SWAT+ exports the total mass and compares the outflow with outflow plus end-of-day storage.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.1.5, Eq. 7:4.1.13–7:4.1.14 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
