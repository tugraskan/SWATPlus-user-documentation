# Auto-Application of Fertilizer

Fertilizer can be applied on a schedule, or automatically when conditions in the field call for it. Automatic application is useful when the exact dates are not known, or when fertilizer should be applied only if the crop needs it.

SWAT+ makes automatic applications with decision tables. A table lists conditions, such as nutrient stress, growth stage, soil water, or date, and the application to make when they are met. The user sets the product, the amount, and how often it can be applied in a year.

Nutrient stress is measured by how far growth is reduced. The stress factor is the fraction of potential growth that a plant can reach with the nitrogen or phosphorus available: 1 means no stress, and lower values mean stronger stress. See [Nitrogen Stress](../../section-5-land-cover-plant/actual-growth/growth-constraints/nitrogen-stress.md) and [Phosphorus Stress](../../section-5-land-cover-plant/actual-growth/growth-constraints/phosphorus-stress.md) for how it is calculated. When several plants are growing, the average is used:

$$
\overline{S} = \frac{1}{n}\sum_{i=1}^{n} S_{i}
$$

where:

* $\overline{S}$ is the average nitrogen or phosphorus stress factor (dimensionless),
* $S_{i}$ is the stress factor of growing plant $i$ (dimensionless), and
* $n$ is the number of plants growing in the hydrologic response unit (HRU).

Fertilizer is applied when the average falls below the threshold set in the table. [Fertilizer Application](fertilizer-application.md) describes how the nutrients are added to the soil.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Average stress factor | Unnumbered | Direct for [nitrogen](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L87-L102) and [phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L104-L119); see known implementation issues below |

**Decision tables.** A schedule in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) lists the tables from [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) that apply to an HRU. They are [checked daily](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190), before the day's plant growth, so the stress factor is that of the day before.

**Stress conditions.** The `n_stress` condition averages the nitrogen stress factor, and `p_stress` does the same for phosphorus. [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L92-L102):

```fortran
          pl_sum = 0
          strs_sum = 0.
          do ipl = 1, pcom(ob_num)%npl
            if (pcom(ob_num)%plcur(ipl)%gro == "y") then
              pl_sum = pl_sum + 1
              strs_sum = strs_sum + pcom(ob_num)%plstr(ipl)%strsn
            end if
          end do
          if (pl_sum > 0) strs_sum = strs_sum / pl_sum

          call cond_real (ic, strs_sum, d_tbl%cond(ic)%lim_const, idtbl)
```

**Applications.** The `fertilize` and `manure` actions [apply a product](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L365-L421) on the same day. The table gives the product in [option](../../../introduction-1/decision-tables/lum.dtl/option.md), the amount in kg/ha in [const](../../../introduction-1/decision-tables/lum.dtl/const.md), the method in [fp](../../../introduction-1/decision-tables/lum.dtl/fp.md), and the number of applications allowed per year in [const2](../../../introduction-1/decision-tables/lum.dtl/const2.md).

**Later applications.** The `fert_future` action [sets a day of the year](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L423-L427) on which fertilizer is applied. The application is [made on that day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L192-L201). If the day has already passed, it is made on that day in the next year. It is always added to the soil, even in a flooded paddy, and is not written to the management output file.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\overline{S}$ | `strs_sum` | Calculated |
| $S_{i}$ | `pcom(ob_num)%plstr(ipl)%strsn` or `%strsp` | Stress factor of the day before |
| $n$ | `pl_sum` | Number of plants growing |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Fields without growing plants:** With no plant growing, the nitrogen and phosphorus stress factors are [zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L92-L102), which means full stress. A rule that tests only for stress then fertilizes bare ground. Water stress is [set to 1](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L79-L83), or no stress, in the same case. Adding the condition that a plant is growing, as the example tables do, avoids this (from source reading).
* **Later applications in two tables:** If two tables attached to the same HRU both use `fert_future`, the run stops with an error, because the list is [allocated again](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_dtbl_actions_init.f90#L55-L63) (from source reading).
* **Later application number:** The number in [obj_num](../../../introduction-1/decision-tables/lum.dtl/obj_num-1.md) selects the later application by its position among the `fert_future` rows of the table. It is [not checked](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L424-L427), so zero or a number that is too high writes outside the list (from source reading).

The issues listed under [Fertilizer Application](fertilizer-application.md) also apply here.

</details>

### Changes from SWAT 2009

* The user sets the amount applied. SWAT 2009 calculated it from the estimated nitrogen in the yield, the nitrogen in the soil and plants, and an application efficiency (SWAT 2009 equations 6:1.8.1 to 6:1.8.6).
* The number of applications per year is limited, instead of the mass of nitrogen per application and per year.
* Phosphorus stress can trigger an application. SWAT 2009 used only nitrogen stress. Under strong phosphorus stress, it set the mineral phosphorus applied to one seventh of the mineral nitrogen.
* Conditions other than stress can be used, and an application can be set for a later day.

The auto-fertilization inputs of SWAT 2009 (Table 6:1-8) correspond to these SWAT+ inputs in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md):

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC, and MGT_OP = 11 | Conditions and actions of the table |
| AUTO_NSTRS | [var](../../../introduction-1/decision-tables/lum.dtl/var.md) `n_stress`, with the threshold in [lim_const](../../../introduction-1/decision-tables/lum.dtl/lim_const.md) |
| AFERT_ID | [option](../../../introduction-1/decision-tables/lum.dtl/option.md) |
| AFRT_SURFACE | [fp](../../../introduction-1/decision-tables/lum.dtl/fp.md), naming a method in [chem_app.ops](../../../introduction-1/management-practices/chem_app.ops/README.md) |
| AUTO_NAPP, AUTO_NYR | [const](../../../introduction-1/decision-tables/lum.dtl/const.md) and [const2](../../../introduction-1/decision-tables/lum.dtl/const2.md) |
| AUTO_EFF, CNYLD, BIO_E, HVSTI, and FMINN | Not used to set the amount |

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.8, Equations 6:1.8.1–6:1.8.6, Table 6:1-8, pp. 365–368. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=392)
