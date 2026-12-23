# Heat Units

Temperature is one of the primary environmental factors governing plant development. Each plant species has a minimum (base) temperature below which growth ceases, an optimum temperature, and an upper threshold. Above the base temperature, development progresses more rapidly as daily mean temperature increases.

Historical canning-crop studies (Boswell, 1926, 1929; Magoon and Culpepper, 1932; Barnard, 1948; Phillips, 1950) established heat unit summation as a reliable measure linking thermal time to plant maturity. SWAT+ uses a direct summation heat index without an upper high-temperature cutoff:

$$
HU = \overline{T}_{\text{av}} - T_{\text{base}} \qquad \text{when } \overline{T}_{\text{av}} > T_{\text{base}} \qquad \text{5:1.1.1}
$$

where:

- $HU$ is the number of heat units accumulated on a given day (heat units, equivalent to $^{\circ}\text{C}\,\text{d}$).
- $\overline{T}_{\text{av}}$ is the mean daily air temperature ($^{\circ}\text{C}$).
- $T_{\text{base}}$ is the plant's minimum temperature for growth ($^{\circ}\text{C}$).

No heat units accumulate on days when the mean temperature is at or below the base temperature. In Figure 5:1-1, the horizontal line is the base temperature of corn ($8\,^{\circ}\text{C}$).

![Figure 5:1-1: Mean daily temperature recorded for Greenfield, Indiana](../../../../.gitbook/assets/gc1.jpg)

The total heat units required for a plant to reach physiological maturity are termed potential heat units:

$$
PHU = \sum_{d=1}^{m} HU \qquad \text{5:1.1.2}
$$

where:

- $PHU$ is the potential heat units required for maturity (heat units).
- $HU$ is the heat units accumulated on day $d$ (heat units).
- $d$ is the day number, starting from planting ($d = 1$).
- $m$ is the number of days required to reach maturity (days).

SWAT+ estimates $PHU$ before the simulation starts, from long-term monthly mean temperatures and the plant's days to maturity. For annuals and perennials, the sum starts on the day when 15% of the year's heat units above $0\,^{\circ}\text{C}$ have accumulated, which represents a typical planting date. If no days to maturity are given, the plant is assumed to use the entire growing season, and $PHU$ is 95% of the heat units above the base temperature for the whole year.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily heat units | 5:1.1.1 | Normalized in `pl_nut_demand`: the daily value is divided by `phumat` before it is accumulated, and negative values are set to zero. |
| Potential heat units | 5:1.1.2 | Direct sum in `plant_init` when `days_mat` is positive, using monthly mean temperatures instead of daily weather. |

Daily thermal-time accumulation takes place in [`pl_nut_demand.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nut_demand.f90#L63-L72) for every active, non-dormant plant in the HRU community. The code divides the daily heat units by the plant's maturity heat units `phumat` and adds the result to the heat-unit fraction `phuacc`, which is $fr_{\text{PHU}}$ on the [Canopy Cover and Height](../../optimal-growth/potential-growth/canopy-cover-and-height.md) page. A second fraction, `phuacc_p`, uses `phumat_p`, which is `phumat` times the [years to maturity](../../../../introduction-1/databases/plants.plt/yrs_mat.md), to track the lifetime development of perennials and trees:

```fortran
        !! update accumulated heat units for the plant
        delg = 0.
        if (pcom(j)%plcur(ipl)%phumat > 0.1) then
          delg = (w%tave - pldb(idp)%t_base) / pcom(j)%plcur(ipl)%phumat
          delg_p = (w%tave - pldb(idp)%t_base) / pcom(j)%plcur(ipl)%phumat_p
        end if
        if (delg < 0.) delg = 0.
        if (delg_p < 0.) delg_p = 0.
        pcom(j)%plcur(ipl)%phuacc = pcom(j)%plcur(ipl)%phuacc + delg
        pcom(j)%plcur(ipl)%phuacc_p = pcom(j)%plcur(ipl)%phuacc_p + delg_p
```

Potential heat units are calculated during initialization, not read from management input. When `days_mat` is positive, [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L172-L209) first finds the planting day `igrow` at 15% of the annual base-zero heat units, and [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L243-L263) then sums the heat units from that day to maturity:

```fortran
            ! calculate heat units from plant day (iday) to maturity (add days to maturity)
            phutot = 0.
            do iday = igrow, igrow + pldb(idp)%days_mat
              if (wgn(iwgn)%lat > 0.) then
                call xmon (iday, mo, day_mo)
              else
                ! find Southern Hemisphere day
                if (iday > 365) then
                  iday_sh = iday - 365
                else
                  iday_sh = iday
                end if
                call xmon (iday_sh, mo, day_mo)
              end if
              tave = (wgn(iwgn)%tmpmx(mo) + wgn(iwgn)%tmpmn(mo)) / 2.
              phuday = tave - pldb(idp)%t_base
              if (phuday > 0.) then
                phutot = phutot + phuday
              end if
            end do
            pcom(j)%plcur(ipl)%phumat = phutot
```

The loop includes both end points, so it covers `days_mat + 1` days. The planting-day search lists the four annual types and `perennial` ([lines 176–178](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L176-L178)). `herb_perennial` is not in the list, so its sum starts from day zero. When `days_mat` is zero, [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L156-L167) sums heat units over the full year and multiplies the total by `.95`. A negative `days_mat` is meant to give heat units to maturity directly, but [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L168-L170) negates the stored `phumat`, which is still zero, instead of using the entered number. `phumat` then stays at zero and `phuacc` does not increase, unless calibration sets `phumat` later. Calibration can later change `phumat` through the `phu_mat` parameter ([`cal_conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_conditions.f90#L182-L190)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HU$ (heat units) | `w%tave - pldb(idp)%t_base` in `pl_nut_demand`; `phuday` in `plant_init` | Calculated; the daily value is not stored separately |
| $\overline{T}_{\text{av}}$ ($^{\circ}\text{C}$) | `w%tave` for daily growth; `tave` for $PHU$ | Daily HRU mean air temperature, see [Chapter 1:1](../../../section-1-climate/chapter-1-1-energy/README.md); monthly mean of `tmpmx` and `tmpmn` in [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md) |
| $T_{\text{base}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $PHU$ (heat units) | `pcom(j)%plcur(ipl)%phumat` | Calculated in `plant_init` |
| $d$ | `iday`, starting at `igrow` | Loop counter in `plant_init` |
| $m$ (days) | `pldb(idp)%days_mat` | `days_mat` in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |

### Changes from SWAT 2009

SWAT 2009 read $PHU$ from the management file. SWAT+ calculates it for each plant from days to maturity and monthly weather-generator temperatures. SWAT+ also stores accumulated heat units as a fraction of maturity (`phuacc`) and keeps a second, multi-year fraction (`phuacc_p`).

### Related literature

- Barnard, J. D. (1948). Heat units as a measure of canning crop maturity. *The Canner* 106:28.
- Boswell, V. G. (1926). The influence of temperature upon the growth and yield of garden peas. *Proceedings of the American Society for Horticultural Science* 23:162–168.
- Boswell, V. G. (1929). *Factors influencing yield and quality of peas—Biophysical and biochemical studies*. Maryland Agricultural Experiment Station Bulletin 306.
- Magoon, C. A., and C. W. Culpepper. (1932). *Response of sweet corn to varying temperatures from time of planting to canning maturity*. U.S. Department of Agriculture Technical Bulletin 312.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 5:1.1, equations 5:1.1.1–5:1.1.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=331)
- Phillips, E. E. (1950). Heat summation theory as applied to canning crops. *The Canner* 27:13–15.
