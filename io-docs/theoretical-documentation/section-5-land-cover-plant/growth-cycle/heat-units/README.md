# Heat Units

Temperature is one of the most important factors governing plant growth. Each plant has its own temperature range, i.e. its minimum, optimum, and maximum for growth. For any plant, a minimum or base temperature must be reached before any growth will take place. Above the base temperature, the higher the temperature the more rapid the growth rate of the plant. Once the optimum temperature is exceeded the growth rate will begin to slow until a maximum temperature is reached at which growth ceases.

In the 1920s and 1930s, canning factories were searching for ways to time the planting of sweet peas so that there would be a steady flow of peas at the peak of perfection to the factory. Crops planted at weekly intervals in the early spring would sometimes come to maturity with only a 1- or 2-day differential while at other times there was a 6- to 8-day differential (Boswell, 1926; 1929). A heat unit theory was suggested (Boswell, 1926; Magoon and Culpepper, 1932) that was revised and successfully applied (Barnard, 1948; Phillips, 1950) by canning companies to determine when plantings should be made to ensure a steady harvest of peas with no "bunching" or "breaks".

The heat unit theory postulates that plants have heat requirements that can be quantified and linked to time to maturity. Because a plant will not grow when the mean temperature falls below its base temperature, the only portion of the mean daily temperature that contributes towards the plant's development is the amount that exceeds the base temperature. To measure the total heat requirements of a plant, the accumulation of daily mean air temperatures above the plant's base temperature is recorded over the period of the plant's growth and expressed in terms of heat units. For example, assume sweet peas are growing with a base temperature of 5°C. If the mean temperature on a given day is 20°C, the heat units accumulated on that day are 20 – 5 = 15 heat units. Knowing the planting date, maturity date, base temperature, and mean daily temperatures, the total number of heat units required to bring a crop to maturity can be calculated.

The heat index used by SWAT+ is a direct summation index. Each degree of the daily mean temperature above the base temperature is one heat unit. This method assumes that the rate of growth is directly proportional to the increase in temperature. It is important to keep in mind that the heat unit theory without a high temperature cutoff does not account for the impact of harmful high temperatures. SWAT+ assumes that all heat above the base temperature accelerates crop growth and development.

![Figure 5:1-1: Mean daily temperature recorded for Greenfield, Indiana](../../../../.gitbook/assets/gc1.jpg)

The mean daily temperature during 1992 for Greenfield, Indiana is plotted in Figure 5:1-1 along with the base temperature for corn (8°C). Crop growth will only occur on those days where the mean daily temperature exceeds the base temperature. The heat unit accumulation for a given day is calculated with the equation:

$$HU = \overline{T}_{\text{av}} - T_{\text{base}} \qquad \text{when } \overline{T}_{\text{av}} > T_{\text{base}} \qquad \text{5:1.1.1}$$

where:

- $HU$ is the number of heat units accumulated on a given day (heat units)
- $\overline{T}_{\text{av}}$ is the mean daily temperature (°C)
- $T_{\text{base}}$ is the plant's base or minimum temperature for growth (°C)

The total number of heat units required for a plant to reach maturity is calculated:

$$PHU = \sum_{d=1}^{m} HU \qquad \text{5:1.1.2}$$

where:

- $PHU$ is the total heat units required for plant maturity (heat units)
- $HU$ is the number of heat units accumulated on day $d$, where $d = 1$ on the day of planting (heat units)
- $m$ is the number of days required for a plant to reach maturity (days)

$PHU$ is also referred to as potential heat units.

When calculating the potential heat units for a plant, the number of days to reach maturity must be known. For most crops, these numbers have been quantified and are easily accessible. For other plants, such as forest or range, the time that the plants begin to develop buds should be used as the beginning of the growing season and the time that the plant seeds reach maturation is the end of the growing season. For the Greenfield, Indiana example, a 120-day corn hybrid was planted on May 15. Summing daily heat unit values, the total heat units required to bring the corn to maturity was 1456.

SWAT+ does not read potential heat units as an input. It estimates them once, at the start of the simulation, from the days to maturity and base temperature of the plant and the long-term monthly temperatures at its location. If the days to maturity is zero, the plant is assumed to be potentially active over the entire growing season:

$$PHU = 0.95 \sum_{d=1}^{365} HU \qquad \text{5:1.1.3}$$

where:

- $PHU$ is the potential heat units (heat units)
- $HU$ is the heat units on day $d$ of the year, calculated from the long-term mean temperature of that month (heat units)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily heat units | 5:1.1.1 | Implemented; each day's value is added as a fraction of the heat units to maturity |
| Potential heat units | 5:1.1.2 | Estimated at initialization from long-term monthly temperatures; see known implementation issues below |
| Potential heat units, days to maturity of zero | 5:1.1.3 | SWAT+ estimate: 95% of the heat units of a whole year |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HU$ | `w%tave - pldb(idp)%t_base`, not below zero | Calculated daily |
| $\overline{T}_{\text{av}}$ | `w%tave`; `tmpmx` and `tmpmn` averages for $PHU$ | Mean of daily maximum and minimum ([climate_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L87)); [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md) |
| $T_{\text{base}}$ | `pldb(idp)%t_base` | [tmp_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) |
| $PHU$ | `pcom(j)%plcur(ipl)%phumat` | Calculated in `plant_init` |
| $d$ | `iday` | Loop counter |
| $m$ | `pldb(idp)%days_mat` | [days_mat](../../../../introduction-1/databases/plants.plt/untitled-18.md) |

The base temperature and days to maturity come from [plants.plt](../../../../introduction-1/databases/plants.plt/README.md), and the monthly temperatures from [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md).

**Daily accumulation.** For each growing, non-dormant plant, SWAT+ divides the day's heat units by the heat units to maturity and adds the result to the accumulated [heat unit fraction](../../optimal-growth/potential-growth/canopy-cover-and-height.md). Nothing is added when the heat units to maturity are 0.1 or less. A second fraction, for the whole life of a perennial or tree, uses the heat units to maturity multiplied by the years to maturity. [pl_nut_demand.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nut_demand.f90#L63-L72):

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

The fraction returns to zero when a plant is [planted](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_plantop.f90#L50) or [killed](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_killop.f90#L73) and when a perennial [enters dormancy](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L46) or [comes out of it](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L95). [Biomass harvest](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L127) and [grazing](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L75) can set it back.

**Days to maturity of zero.** [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L156-L167):

```fortran
          if (pldb(idp)%days_mat < 1.e-6 .and. pldb(idp)%days_mat > -1.e-6) then
            ! if zero assume growing season over entire year
            phutot = 0.
            do iday = 1, 365
              call xmon (iday, mo, day_mo)
              tave = (wgn(iwgn)%tmpmx(mo) + wgn(iwgn)%tmpmn(mo)) / 2.
              phuday = tave - pldb(idp)%t_base
              if (phuday > 0.) then
                phutot = phutot + phuday
              end if
            end do
            pcom(j)%plcur(ipl)%phumat = .95 * phutot
```

**Positive days to maturity.** For annuals and for plants of type `perennial`, the sum starts on the first day that the [base-zero heat units](heat-unit-scheduling.md) of the year exceed [0.15 of the annual total](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L181). In the Southern Hemisphere the search starts from the middle of the year. [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L196-L207):

```fortran
                phuday = tave
                if (phuday > 0.) then
                  phutot = phutot + phuday
                end if
                if (phutot > phu0) then
                  if (wgn(iwgn)%lat > 0.) then
                    igrow = iday
                  else
                    igrow = iday_sh
                  end if
                  exit   ! exit on plant day at 0.15 base 0 heat units
                end if
```

Plant types `null` and `null1` instead start at the [end of day-length dormancy](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L212-L241). The daily values are then summed from the start day through the start day plus the days to maturity, which is one more day than $m$. [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L244-L263):

```fortran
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

The `phu_mat` [calibration parameter](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_conditions.f90#L182-L189) can change the heat units to maturity.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Herbaceous perennials start at January 1:** A start day is set only for annuals and the types `perennial`, `null`, and `null1` ([`plant_init.f90#L174-L241`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L174-L241)). For other types, such as `herb_perennial`, the heat units to maturity are summed from the beginning of the year (from source reading).
* **Negative days to maturity:** A negative value does not supply heat units: the stored value stays zero and the plant accumulates none ([`plant_init.f90#L168-L170`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L168-L170)) (from source reading).

</details>

### Changes from SWAT 2009

- Potential heat units are no longer a management input. SWAT+ estimates them from days to maturity, base temperature, and long-term monthly temperatures.
- A days to maturity of zero gives 95% of a whole year's heat units.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:1.1, Equations 5:1.1.1–5:1.1.2, pp. 305–307. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=331)
- Barnard, J.D. 1948. Heat units as a measure of canning crop maturity. The Canner 106:28.
- Boswell, V.G. 1926. The influence of temperature upon the growth and yield of garden peas. Proc. Amer. Soc. Hort. Sci. 23:162-168.
- Boswell, V.G. 1929. Factors influencing yield and quality of peas—Biophysical and biochemical studies. Maryland Agr. Exp. Sta. Bul. 306.
- Magoon, C.A. and C.W. Culpepper. 1932. Response of sweet corn to varying temperatures from time of planting to canning maturity. U.S.D.A. tech. Bull. 312.
- Phillips, E.E. 1950. Heat summation theory as applied to canning crops. The Canner 27:13-15.
