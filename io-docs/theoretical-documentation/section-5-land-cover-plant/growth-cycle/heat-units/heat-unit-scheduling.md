# Heat Unit Scheduling

As thermal-time summation proved reliable for predicting crop harvest dates, it was extended to predict phenological development stages such as flowering (Cross and Zuber, 1972) and to schedule watershed management operations.

SWAT+ allows management operations to be timed by calendar date, by decision-table conditions, or by fraction of potential heat units. When timing by heat units, operation triggers are expressed relative to maturity potential heat units for an active crop, or relative to annual base-zero heat units when no plant is growing. Note that weather-driven heat unit scheduling can occasionally cause fertilizer or pesticide applications to coincide with rainfall events.

![](../../../../.gitbook/assets/gc2.jpg)

For an actively growing crop, operation heat unit fractions divide heat units accumulated since planting by crop $PHU$ (allowing fractions above $1.0$, such as $1.16$ for pre-harvest dry-down after physiological maturity).

When no plant is growing in the HRU—prior to planting or following kill operations—SWAT+ tracks a climate-only base-zero thermal index ($T_{\text{base}} = 0\,^{\circ}\text{C}$):

$$
HU_0 = \overline{T}_{\text{av}} \qquad \text{when } \overline{T}_{\text{av}} > 0\,^{\circ}\text{C} \qquad \text{5:1.1.3}
$$

where:

- $HU_0$ is the number of base-zero heat units accumulated on a given day (heat units).
- $\overline{T}_{\text{av}}$ is the mean daily air temperature ($^{\circ}\text{C}$).

Total annual base-zero potential heat units are summed over the year:

$$
PHU_0 = \sum_{d=1}^{365} HU_0 \qquad \text{5:1.1.4}
$$

where:

- $PHU_0$ is the annual total of base-zero heat units (heat units), estimated from long-term monthly weather-generator data.
- $d$ is the day of the year.
- $HU_0$ is the number of base-zero heat units accumulated on a given day (heat units).

![](../../../../.gitbook/assets/gc3.jpg)

Once planting initiates crop growth, heat unit scheduling switches from normalized base-zero heat units to plant heat units ($fr_{\text{PHU}}$) until the plant is killed.

![](../../../../.gitbook/assets/gc4.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:1.1.3 Daily base-zero heat units | $HU_0 = \overline{T}_{\text{av}} \qquad \text{when } \overline{T}_{\text{av}} > 0\,^{\circ}\text{C}$ | **Normalized in `hru_control` and `climate_control`**: positive `tave` is divided by `phutot` as it is accumulated |
| 5:1.1.4 Annual base-zero heat units | $PHU_0 = \sum_{d=1}^{365} HU_0$ | **Monthly approximation in `cli_initwgn`**: positive monthly mean temperature times days per month, summed over 12 months |

Long-term annual base-zero heat units `wgn_pms(iwgn)%phutot` (Equation 5:1.1.4) are summed from monthly mean temperatures and days per month in [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L176):

```fortran
        if (tav > 0.) wgn_pms(iwgn)%phutot = wgn_pms(iwgn)%phutot + tav * mdays
```

Normalized base-zero heat units (`phubase0`) for weather stations are accumulated daily and reset at year-end in [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L247-L256) (and HRU-level `phubase(j)` is similarly updated at lines 230–231 of `hru_control`):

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

During daily management dispatch, `mgt_operatn` selects either `phubase(j)` (`gro == "n"`) or plant `phuacc` (`gro == "y"`, see [General Management](../../../section-6-management-practices/general-management/README.md)) and triggers scheduled operations in [`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L71-L85):

```fortran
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

Other inputs and state used here: daily base-zero fraction, held in `phubase(j)`, `wst%weat%phubase0` (accumulated in `hru_control` / `climate_control`; used by `mgt_operatn` and decision tables (`conditions`)); operation heat unit fraction, held in `mgt%husc` (management schedule trigger; see [Chapter 6:1](../../../section-6-management-practices/general-management/README.md)); plant heat unit fraction, held in `pcom(j)%plcur(ipl)%phuacc` (see [Heat Units](README.md)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $PHU_0$ (heat units) | `wgn_pms(iwgn)%phutot` | Long-term mean base-zero annual sum in `cli_initwgn` |
| $HU_0$, $\overline{T}_{\text{av}}$ | `w%tave`, `wst(iwst)%weat%tave` when positive | Daily mean air temperature ($^{\circ}\text{C}$); see [Section 1](../../../section-1-climate/chapter-1-1-energy/README.md) |

### Changes from SWAT 2009

SWAT+ moves operation heat-unit evaluation into `mgt_operatn` (complemented by `lum.dtl` decision tables reading `phubase0` or `phuacc`), maintains station-level `phubase0` alongside HRU `phubase(j)`, and derives default `phumat` from weather-generator normals in `plant_init`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:1.1, Eqs. 5:1.1.3–5:1.1.4 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Cross, H.Z. and M.S. Zuber. 1972. Prediction of flowering dates in maize based on different methods of estimating thermal units. Agronomy Journal 64:351-355.
