# Heat Unit Scheduling

As the heat unit theory was proven to be a reliable predictor of harvest dates for all types of crops, it was adapted by researchers for prediction of the timing of other plant development stages such as flowering (Cross and Zuber, 1972). The successful adaptation of heat units to predict the timing of plant stages has subsequently led to the use of heat units to schedule management operations.

SWAT+ allows management operations to be scheduled by day or by fraction of potential heat units. For each operation the model checks to see if a month and day has been specified for timing of the operation. If this information is provided, SWAT+ will perform the operation on that month and day. If the month and day are not specified, the model requires a fraction of potential heat units to be specified. As a general rule, if exact dates are available for scheduling operations, these dates should be used.

Scheduling by heat units allows the model to time operations as a function of temperature. This method of timing is useful for several situations. When very large watersheds are being simulated where the climate in one portion of the watershed is different enough from the climate in another section of the watershed to affect timing of operations, heat unit scheduling may be beneficial. By using heat unit scheduling, only one generic management file has to be made for a given land use. This generic set of operations can then be used wherever the land use is found in the watershed. Also, in areas where the climate can vary greatly from year to year, heat unit scheduling will allow the model to adjust the timing of operations to the weather conditions for each year.

While scheduling by heat units is convenient, there are some negatives to using this type of scheduling that users need to take into consideration. In the real world, applications of fertilizer or pesticide are generally not scheduled on a rainy day. However, when applications are scheduled by heat units, the user has no knowledge of whether or not the heat unit fraction that triggers the application will occur on a day with rainfall. If they do coincide, there will be a significant amount of the applied material transported with surface runoff (assuming runoff is generated on that day), much higher than if the application took place even one day prior to the rainfall event.

To schedule by heat units, the timing of the operations is expressed as fractions of the potential heat units for the plant or fraction of maturity. Let us use the following example for corn in Indiana.

| Date | Operation | Heat units accumulated | Fraction of $PHU$ |
| --- | --- | --- | --- |
| April 24 | Tandem disk | | |
| April 30 | Tandem disk | | |
| May 7 | Field cultivator | | |
| May 15 | Plant corn ($PHU$ = 1456) | 0 | 0.00 |
| June 3 | Row cultivator | 165 | 0.11 |
| June 17 | Row cultivator | 343 | 0.24 |
| October 15 | Harvest and kill | 1686 | 1.16 |
| October 29 | Tandem disk | | |
| November 5 | Chisel | | |

The number of heat units accumulated for the different operation timings is calculated by summing the heat units for every day starting with the planting date (May 15) and ending with the day the operation takes place. To calculate the [fraction of potential heat units](../../optimal-growth/potential-growth/canopy-cover-and-height.md) at which the operation takes place, the heat units accumulated are divided by the $PHU$ for the crop (1456).

Note that the fraction of $PHU$ for the harvest operation is 1.16. The fraction is greater than 1.0 because corn is allowed to dry down prior to harvesting. The model will simulate plant growth until the crop reaches maturity (where maturity is defined as $PHU$ = 1456). From that point on, plants will not grow or take up nutrients. They will stand in the HRU until converted to residue or harvested.

While the operations after planting have been scheduled by fraction of $PHU$, operations (including planting) which occur during periods when no crop is growing must still be scheduled. To schedule these operations, SWAT+ keeps track of a second heat index where heat units are summed over the entire year using $T_{\text{base}}$ = 0°C. This heat index is solely a function of the climate and is termed the base zero heat index. For the base zero index, the heat units accumulated on a given day are:

$$HU_0 = \overline{T}_{\text{av}} \qquad \text{when } \overline{T}_{\text{av}} > 0\,^{\circ}\text{C} \qquad \text{5:1.1.4}$$

where:

- $HU_0$ is the number of base zero heat units accumulated on a given day (heat units)
- $\overline{T}_{\text{av}}$ is the mean daily temperature (°C)

The total number of heat units for the year is calculated:

$$PHU_0 = \sum_{d=1}^{365} HU_0 \qquad \text{5:1.1.5}$$

where:

- $PHU_0$ is the total base zero heat units (heat units)
- $HU_0$ is the number of base zero heat units accumulated on day $d$ (heat units)
- $d$ is the day of the year, from 1 on January 1 to 365 on December 31

$PHU_0$ is the average calculated by SWAT+ using long-term weather data.

For the example watershed in Indiana, $PHU_0$ = 4050. The heat unit fractions for the remaining operations are calculated using this value for potential heat units.

| Date | Operation | Base zero heat units accumulated | Plant heat units accumulated | Fraction of $PHU_0$ ($PHU_0$ = 4050) | Fraction of $PHU$ ($PHU$ = 1456) |
| --- | --- | --- | --- | --- | --- |
| April 24 | Tandem disk | 564 | | 0.14 | |
| April 30 | Tandem disk | 607 | | 0.15 | |
| May 7 | Field cultivator | 696 | | 0.17 | |
| May 15 | Plant corn ($PHU$ = 1456) | 826 | 0 | 0.20 | |
| June 3 | Row cultivator | 1136 | 165 | | 0.11 |
| June 17 | Row cultivator | 1217 | 343 | | 0.24 |
| October 15 | Harvest and kill | 3728 | 1686 | | 1.16 |
| October 29 | Tandem disk | 3860 | | 0.95 | |
| November 5 | Chisel | 3920 | | 0.97 | |

As stated previously, SWAT+ always keeps track of base zero heat units. The base zero heat unit scheduling is used any time there are no plants growing in the HRU (before and including the plant operation and after the kill operation). Once plant growth is initiated, the model switches to plant heat unit scheduling until the plant is killed.

The following heat unit fractions have been found to provide reasonable timings for the specified operations:

| Fraction | Operation | Fraction of |
| --- | --- | --- |
| 0.15 | Planting | $PHU_0$ |
| 1.0 | Harvest/kill for crops with no dry-down | $PHU$ |
| 1.2 | Harvest/kill for crops with dry-down | $PHU$ |
| 0.6 | Hay cutting operation | $PHU$ |

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily base zero heat units | 5:1.1.4 | Implemented; each day's value is added as a fraction of $PHU_0$ |
| Annual base zero heat units | 5:1.1.5 | Implemented from long-term monthly mean temperatures; see known implementation issues below |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HU_0$ | `w%tave`, when above zero | Calculated daily |
| $\overline{T}_{\text{av}}$ | `w%tave` | Daily mean air temperature |
| $PHU_0$ | `wgn_pms(iwgn)%phutot` | [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md) monthly maximum and minimum temperatures |
| $d$ | month loop, `mdays` days each | Calendar |

**Annual total.** For each month with a mean temperature above zero, the mean is multiplied by the days in the month. [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L165-L176):

```fortran
      do mon = 1, 12
        mdays = 0
        tav = 0.
        mdays = ndays(mon+1) - ndays(mon)
        tav = (wgn(iwgn)%tmpmx(mon) + wgn(iwgn)%tmpmn(mon)) / 2.
        if (tav > tmax) tmax = tav
        if (tav < tmin) tmin = tav
        summx_t = summx_t + wgn(iwgn)%tmpmx(mon)
        summn_t = summn_t + wgn(iwgn)%tmpmn(mon)

        !! calculate total potential heat units
        if (tav > 0.) wgn_pms(iwgn)%phutot = wgn_pms(iwgn)%phutot + tav * mdays
```

**Daily fraction.** Each HRU adds the day's share of $PHU_0$. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L229-L232):

```fortran
        !! update base zero total heat units
        if (w%tave > 0. .and. wgn_pms(iwgn)%phutot > 0.01) then
           phubase(j) = phubase(j) + w%tave / wgn_pms(iwgn)%phutot
        end if
```

**Scheduled operations.** The month, day, and heat unit fraction are the [mon](../../../../introduction-1/landuse-and-management/management.sch/mon.md), [day](../../../../introduction-1/landuse-and-management/management.sch/day.md), and [hu_sch](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) values in [management.sch](../../../../introduction-1/landuse-and-management/management.sch/README.md). Only the next operation in the list is checked, so an operation that has not been triggered holds back all the operations after it. A dated operation is performed [on its date](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L49-L62). An operation with a heat unit fraction above zero is performed once the fraction is exceeded; if it also has a date, whichever comes first triggers it. An operation with neither is never performed. The fraction compared is the HRU's base zero fraction if the plant named by the operation is not growing, and that plant's own [heat unit fraction](README.md) if it is. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L85):

```fortran
        ipl = Max(mgt%op2, 1)
        if (pcom(j)%plcur(ipl)%gro == "n") then
          aphu = phubase(j)
        else
          aphu = pcom(j)%plcur(ipl)%phuacc
        end if
        !if (dorm_flag == 1) aphu = 999.
        do while (mgt%husc > 0. .and. aphu > mgt%husc)
          call mgt_sched (isched)
          if (sched(isched)%num_ops == 1) exit
          ipl = Max(mgt%op2, 1)
          if (pcom(j)%plcur(ipl)%gro == "n") then
            aphu = phubase(j)
          else
            aphu = pcom(j)%plcur(ipl)%phuacc
          end if
          !if (dorm_flag == 1) aphu = 999.
          if (mgt%op == "skip") then
           call mgt_sched (isched)
          end if
          if (yr_skip(j) == 1) exit
        end do
```

**Decision tables.** Tables in [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md) can test the plant fraction (`phu_plant`) or a base zero fraction (`phu_base0`). The latter is a [separate total for each weather station](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L145-L157), which resets only at the end of the year. [climate_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L246-L256):

```fortran
!! Base Zero Heat Units
      do iwst = 1, db_mx%wst
        iwgn = wst(iwst)%wco%wgn
        if (wgn_pms(iwgn)%phutot > 0.) then
          if (wst(iwst)%weat%tave > 0.) wst(iwst)%weat%phubase0 = wst(iwst)%weat%phubase0   &
                                            + wst(iwst)%weat%tave / wgn_pms(iwgn)%phutot
        else
          wst(iwst)%weat%phubase0 = 0.
        end if
        if (time%end_yr == 1) wst(iwst)%weat%phubase0 = 0.
      end do
```

**When the HRU fraction restarts.** The HRU base zero fraction restarts at zero at the [end of December 31](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L358-L363) in the Northern Hemisphere and on [day 181](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L251-L260) in the Southern Hemisphere. It also restarts after a scheduled [harvest and kill](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L331-L333) or a decision-table [kill](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L624-L625), but not after a scheduled kill or a decision-table harvest and kill.

**After maturity.** Biomass growth and nutrient uptake [stop](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L39), but a mature plant that still has leaf area [continues to transpire](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L115).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Base zero fraction restarts after some kills:** The HRU fraction returns to zero after a scheduled harvest and kill ([`mgt_sched.f90#L331-L333`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L331-L333)) or a decision-table kill ([`actions.f90#L624-L625`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L624-L625)). A later operation with a high base zero fraction, such as fall tillage at 0.95, is then not reached that year and can hold back the schedule. This differs from the example above, where the total runs through the whole year (from source reading).
* **Harvest and kill resets other plants:** A scheduled harvest and kill also resets the heat unit fraction and the stress values and totals of every growing plant in the community, including plants the operation does not name ([`mgt_sched.f90#L268-L333`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L268-L333)) (from source reading).

</details>

### Changes from SWAT 2009

- Potential heat units for plants are calculated by SWAT+ rather than entered by the user.
- Decision tables can also schedule operations by plant or base zero heat unit fraction.

| SWAT 2009 variable (file) | SWAT+ |
| --- | --- |
| PHU and HEAT UNITS (.mgt) | Not inputs; see [Heat Units](README.md) |
| HUSC (.mgt) | [hu_sch](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) in management.sch |
| T_BASE (crop.dat) | [tmp_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in plants.plt |

### Related literature

- Cross, H.Z. and M.S. Zuber. 1972. Prediction of flowering dates in maize based on different methods of estimating thermal units. Agronomy Journal 64:351-355.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:1.1.1, Equations 5:1.1.3–5:1.1.4, pp. 307–310. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=333)
