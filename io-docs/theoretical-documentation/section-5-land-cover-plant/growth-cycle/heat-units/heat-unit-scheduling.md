# Heat Unit Scheduling

As thermal-time summation proved reliable for predicting crop harvest dates, it was extended to predict phenological development stages such as flowering (Cross and Zuber, 1972) and to schedule watershed management operations.

SWAT+ allows management operations to be timed by calendar date, by decision-table conditions, or by fraction of potential heat units. When timing by heat units, operation triggers are expressed relative to maturity potential heat units for an active crop, or relative to annual base-zero heat units when no plant is growing. Note that weather-driven heat unit scheduling can occasionally cause fertilizer or pesticide applications to coincide with rainfall events.

![](../../../../.gitbook/assets/gc2.jpg)

For an actively growing crop, operation heat unit fractions divide heat units accumulated since planting by crop $PHU$ (allowing fractions above $1.0$, such as $1.16$ for pre-harvest dry-down after physiological maturity).

When no plant is growing in the HRU—prior to planting or following kill operations—SWAT+ tracks a climate-only base-zero thermal index ($T_{\text{base}} = 0\,^{\circ}\text{C}$):

$$HU_0 = \overline{T}_{\text{av}} \qquad \text{when } \overline{T}_{\text{av}} > 0\,^{\circ}\text{C} \qquad \text{5:1.1.3}$$

where $HU_0$ is the base-zero heat units accumulated on a given day ($\text{heat units}$) and $\overline{T}_{\text{av}}$ is the mean daily air temperature ($^{\circ}\text{C}$). Total annual base-zero potential heat units are summed over the year:

$$PHU_0 = \sum_{d=1}^{365} HU_0 \qquad \text{5:1.1.4}$$

where $PHU_0$ is the annual base-zero potential heat units ($\text{heat units}$), estimated automatically from long-term monthly weather-generator data.

![](../../../../.gitbook/assets/gc3.jpg)

Once planting initiates crop growth, heat unit scheduling switches from normalized base-zero heat units to plant heat units ($fr_{\text{PHU}}$) until the plant is killed.

![](../../../../.gitbook/assets/gc4.jpg)

### Source Code Implementation

**Classification: Direct implementation (`cli_initwgn` base-zero normals; `climate_control` & `mgt_operatn` scheduling).**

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

Table 5:1-1: SWAT+ input variables that pertain to heat unit scheduling.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{\text{base}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $PHU_0$ (heat units) | `wgn_pms(iwgn)%phutot` | Long-term mean base-zero annual sum in `cli_initwgn` |
| Daily base-zero fraction | `phubase(j)`, `wst%weat%phubase0` | Accumulated in `hru_control` / `climate_control`; used by `mgt_operatn` and decision tables (`conditions`) |
| Operation heat unit fraction | `mgt%husc` | Management schedule trigger; see [Chapter 6:1](../../../section-6-management-practices/general-management/README.md) |
| Plant heat unit fraction | `pcom(j)%plcur(ipl)%phuacc` | See [Heat Units](README.md) |

### Related literature

Cross and Zuber (1972) demonstrated thermal-unit scheduling across crop growth stages, adapted into SWAT management scheduling in Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ moves operation heat-unit evaluation into `mgt_operatn` (complemented by `lum.dtl` decision tables reading `phubase0` or `phuacc`), maintains station-level `phubase0` alongside HRU `phubase(j)`, and derives default `phumat` from weather-generator normals in `plant_init`.
