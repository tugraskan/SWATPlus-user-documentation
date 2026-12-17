# Pesticide in the Water

Pesticide mass in the reach water layer increases through upstream and landscape inflow, benthic sediment resuspension, dissolved upward diffusion from bed sediment, and aqueous parent-pesticide metabolite production. Water-column pesticide mass decreases through downstream outflow, aqueous chemical or biological degradation, volatilization to the atmosphere, particulate settling to bed sediment, and downward dissolved diffusion.

### Source Code Implementation

**Classification: Direct structure with SWAT+ temperature weighting (`ch_rtpest` mixes inflow and storage water temperature and caps flow travel time at 1 day).**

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

Table: SWAT+ water-column timing and thermal controls in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Total channel water volume ($\text{m}^3$) | `wtrin = ht1%flo + ch_stor(jrch)%flo` | Combined inflow and stored water in `ch_rtpest` |
| Mixed water temperature ($^{\circ}\text{C}$) | `temp_wat` (floored at `0.1` °C) | Volume-weighted inflow and storage temperature |
| Reaction travel time ($\text{days}$) | `tday = min(1.0, rttime / 24.0)` | Flow duration factor gating daily water processes |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.1.

### Changes from SWAT 2009

SWAT+ computes flow duration `tday = min(1.0, rttime / 24.0)` identically, extends routing across all simulated pesticides in `cs_db%pest_num`, and evaluates a volume-weighted water-column temperature (`temp_wat`) for optional temperature-dependent aqueous decay.
