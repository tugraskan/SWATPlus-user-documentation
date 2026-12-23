# Heat Unit Scheduling

As thermal-time summation proved reliable for predicting crop harvest dates, it was extended to predict phenological development stages such as flowering (Cross and Zuber, 1972) and to schedule watershed management operations.

SWAT+ allows management operations to be timed by calendar date, by decision-table conditions, or by fraction of potential heat units. When timing by heat units, operation triggers are expressed relative to maturity potential heat units for an active crop, or relative to annual base-zero heat units when no plant is growing. Note that weather-driven heat unit scheduling can occasionally cause fertilizer or pesticide applications to coincide with rainfall events.

For an actively growing crop, operation heat unit fractions divide heat units accumulated since planting by crop $PHU$ (allowing fractions above $1.0$, such as $1.16$ for pre-harvest dry-down after physiological maturity).

When no plant is growing in the HRU—prior to planting or following kill operations—SWAT+ uses a climate-only base-zero thermal index ($T_{\text{base}} = 0\,^{\circ}\text{C}$):

$$
HU_0 = \overline{T}_{\text{av}} \qquad \text{when } \overline{T}_{\text{av}} > 0\,^{\circ}\text{C} \qquad \text{5:1.1.3}
$$

where:

- $HU_0$ is the base-zero heat units accumulated on a given day (heat units).
- $\overline{T}_{\text{av}}$ is the mean daily air temperature ($^{\circ}\text{C}$).

Total annual base-zero potential heat units are summed over the year:

$$
PHU_0 = \sum_{d=1}^{365} HU_0 \qquad \text{5:1.1.4}
$$

where:

- $PHU_0$ is the annual base-zero potential heat units (heat units), estimated automatically from long-term monthly weather-generator data.
- $HU_0$ is the base-zero heat units accumulated on day $d$ (heat units).
- $d$ is the day of the year.

Once planting initiates crop growth, heat unit scheduling switches from normalized base-zero heat units to [plant heat units](README.md) until the plant is killed. The following SWAT 2009 example for corn in Indiana shows both indexes, with $PHU_0 = 4050$ and $PHU = 1456$:

| Date | Operation | Base-zero heat units accumulated | Plant heat units accumulated | Fraction of $PHU_0$ | Fraction of $PHU$ |
| --- | --- | --- | --- | --- | --- |
| April 24 | Tandem disk | 564 |  | 0.14 |  |
| April 30 | Tandem disk | 607 |  | 0.15 |  |
| May 7 | Field cultivator | 696 |  | 0.17 |  |
| May 15 | Plant corn | 826 | 0 | 0.20 | 0.00 |
| June 3 | Row cultivator | 1136 | 165 |  | 0.11 |
| June 17 | Row cultivator | 1217 | 343 |  | 0.24 |
| October 15 | Harvest and kill | 3728 | 1686 |  | 1.16 |
| October 29 | Tandem disk | 3860 |  | 0.95 |  |
| November 5 | Chisel | 3920 |  | 0.97 |  |

SWAT 2009 suggests these fractions as reasonable timings:

| Operation | Heat unit fraction | Basis |
| --- | --- | --- |
| Planting | 0.15 | $PHU_0$ |
| Harvest and kill, crops with no dry-down | 1.0 | $PHU$ |
| Harvest and kill, crops with dry-down | 1.2 | $PHU$ |
| Hay cutting | 0.6 | $PHU$ |

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily base-zero heat units | 5:1.1.3 | Normalized in `hru_control` and `climate_control`: positive `tave` is divided by `phutot` before it is accumulated. |
| Annual base-zero heat units | 5:1.1.4 | Monthly approximation in `cli_initwgn`: each positive monthly mean temperature is multiplied by the days in the month and summed over 12 months. |
| Operation timing | None | `mgt_operatn` runs a scheduled operation when the accumulated fraction exceeds the entered fraction `mgt%husc`. |

Long-term annual base-zero heat units `wgn_pms(iwgn)%phutot` (Equation 5:1.1.4) are summed from monthly mean temperatures and days per month in [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L176):

```fortran
        if (tav > 0.) wgn_pms(iwgn)%phutot = wgn_pms(iwgn)%phutot + tav * mdays
```

SWAT+ keeps two running base-zero fractions. The HRU fraction `phubase(j)` is used by the management schedule and is updated daily in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L229-L232):

```fortran
        !! update base zero total heat units
        if (w%tave > 0. .and. wgn_pms(iwgn)%phutot > 0.01) then
           phubase(j) = phubase(j) + w%tave / wgn_pms(iwgn)%phutot
        end if
```

It is reset to zero at the end of each simulated year at northern latitudes ([`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L356-L363)) and on day 181 at southern latitudes ([`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L251-L260)). A scheduled harvest-and-kill operation also resets it when a plant in the community is growing ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L333)). In the example above, the October 29 and November 5 operations would therefore not reach their fractions of 0.95 and 0.97 that autumn in SWAT+. Fractions for operations that follow a harvest-and-kill operation should be counted from that operation.

The weather-station fraction `phubase0` is used by decision tables. It is accumulated daily and reset at year-end for all latitudes in [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L247-L256):

```fortran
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

During daily management dispatch, `mgt_operatn` compares the entered fraction with `phubase(j)` if the plant is not growing (`gro == "n"`) or with the plant's `phuacc` if it is (`gro == "y"`, see [General Management](../../../section-6-management-practices/general-management/README.md)). It then triggers scheduled operations in [`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L85):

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

The plant number `mgt%op2` is assigned only inside `mgt_sched`, while an operation runs ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L68-L82)). `mgt_sched` then loads the next operation, whose `op2` is still zero ([line 632](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L632)). From source reading, the test above therefore always uses the first plant in the community, even when the operation names another plant.

Decision tables in `lum.dtl` can use the same indexes: the `phu_plant` condition reads `phuacc` of the first plant that has accumulated heat units, and `phu_base0` reads `phubase0` ([`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L121-L157)). The operation fraction `mgt%husc` is [hu\_sch](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) in `management.sch`. The plant fraction depends on the plant's own base temperature, [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md), `pldb(idp)%t_base`, not on the zero base used on this page.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HU_0$ (heat units) | `w%tave` or `wst(iwst)%weat%tave`, when positive | Calculated; stored only as a fraction of $PHU_0$ |
| $\overline{T}_{\text{av}}$ ($^{\circ}\text{C}$) | `w%tave` for the HRU; `wst(iwst)%weat%tave` for the station; `tav` for $PHU_0$ | Daily mean air temperature, see [Chapter 1:1](../../../section-1-climate/chapter-1-1-energy/README.md); monthly mean from [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md) for `tav` |
| $PHU_0$ (heat units) | `wgn_pms(iwgn)%phutot` | Calculated in `cli_initwgn` |
| $d$ | Not used | The code sums over months (`mon`) and days per month (`mdays`) |

### Changes from SWAT 2009

SWAT+ adds decision-table timing beside the date and heat-unit schedule, and it keeps a station-level base-zero fraction (`phubase0`) alongside the HRU fraction (`phubase(j)`). Plant $PHU$ is no longer a management input; see [Heat Units](README.md).

### Related literature

- Cross, H. Z., and M. S. Zuber. (1972). Prediction of flowering dates in maize based on different methods of estimating thermal units. *Agronomy Journal* 64:351–355.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 5:1.1.1, equations 5:1.1.3–5:1.1.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=333)
