# Pesticide in the Water

Pesticide mass in the reach water layer increases through upstream and landscape inflow, benthic sediment resuspension, dissolved upward diffusion from bed sediment, and aqueous parent-pesticide metabolite production. Water-column pesticide mass decreases through downstream outflow, aqueous chemical or biological degradation, volatilization to the atmosphere, particulate settling to bed sediment, and downward dissolved diffusion.

The calculation uses the water that enters the reach during the day plus the water already in storage. The temperature of that water is the volume-weighted mean of the two sources. The reaction time is the travel time through the reach, with an upper limit of one day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Reach water volume and temperature | Not an equation | **SWAT+ addition**. The temperature is at least 0.1 °C. It is used for temperature-dependent degradation. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L58-L69) |
| Reaction time | Not an equation | **Direct**. Travel time in days, limited to one day. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L115-L117) |

For each simulated pesticide (`ipest = 1, cs_db%num_pests`), total reach water volume (`wtrin = ht1%flo + ch_stor(jrch)%flo`) and volume-weighted water temperature (`temp_wat`, floored at `0.1` °C) are evaluated in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L55-L69):

```fortran
      do ipest = 1, cs_db%num_pests
        jpst = cs_db%pest_num(ipest)

        !! volume of water entering reach and stored in reach
        wtrin = ht1%flo + ch_stor(jrch)%flo

        !! use channel water temperature (inflow + storage weighted) for aquatic/benthic decay
        if (wtrin > 1.e-6) then
          temp_wat = (ht1%flo * ht1%temp + ch_stor(jrch)%flo * ch_stor(jrch)%temp) / wtrin
        else if (ch_stor(jrch)%flo > 1.e-6) then
          temp_wat = ch_stor(jrch)%temp
        else
          temp_wat = ht1%temp
        end if
        if (temp_wat <= 0.) temp_wat = 0.1
```

Whenever daily inflow plus storage flow rate exceeds `1.e-9` $\text{m}^3/\text{s}$, in-stream flow duration $TT$ (`tday`) is converted from hours and capped at one day in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L116-L117):

```fortran
          tday = rttime / 24.0
          if (tday > 1.0) tday = 1.0
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Reach water volume ($\text{m}^3$) | `wtrin` | Inflow plus main-channel storage |
| Water temperature (°C) | `temp_wat` | Volume-weighted mean of inflow and storage |
| Reaction time (days) | `tday` | Rating-curve travel time |

### Changes from SWAT 2009

SWAT+ keeps the travel time limit of one day. It adds a mixed water temperature for the optional temperature adjustment of degradation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
