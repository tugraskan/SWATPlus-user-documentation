# Auto-Application of Fertilizer

SWAT+ uses decision tables to trigger fertilizer and manure applications in a hydrologic response unit (HRU). An alternative can combine a nutrient stress threshold with crop growth stage, time of year, or other conditions. When all required conditions are satisfied, the associated action applies a specified amount of product or schedules a later fertilizer application.

Nitrogen and phosphorus stress conditions compare the mean nutrient growth factor of actively growing plants with a threshold. A lower factor indicates stronger nutrient limitation. Each growing plant contributes equally.

$$
\overline{S}_{x} = \begin{cases}
\displaystyle\frac{1}{n}\sum_{i=1}^{n} S_{x,i} & n>0\\
0 & n=0
\end{cases} \qquad \text{6:1.8.1}
$$

where:

- $\overline{S}_{x}$ is the mean nutrient growth factor of the HRU (dimensionless).
- $n$ is the number of growing plants.
- $i$ is the index of a growing plant.
- $S_{x,i}$ is the nutrient growth factor of plant $i$ (dimensionless).

A rule that checks for a low factor can match on bare ground because the mean defaults to zero when no plants are growing.

See [Fertilizer Application](fertilizer-application.md) for the conversion from the applied product mass to nutrient additions.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:1.8.1 Mean nutrient growth factor | Mean of $S_{x,i}$ over the $n$ growing plants, or 0 when $n = 0$ | **Direct**. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L87-L119) averages growing plants and compares zero when none are growing. |
| Conditional trigger and product rate | Not an equation | **Modified**. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L420) use matching alternatives and configured rates. The action names are `fertilize` and `manure`, with `n_stress` and `p_stress` conditions. |
| Per-action count limit | Not an equation | **Direct**. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L370-L395) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L403-L420) implement a count limit, with initialization and annual reset in [hru_dtbl_actions_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_dtbl_actions_init.f90#L50-L53) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L203-L207). |
| Deferred fertilizer application | Not an equation | **Direct**. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L424-L427) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L192-L201) store, execute and clear the event, subject to the slot caveats above. |
| SWAT 2009 equations 6:1.8.1–6:1.8.6 | Not an equation | **Not implemented**. The legacy yield estimate, harvest update, nitrogen deficit and conversion of a calculated nitrogen amount to product mass are absent from these actions. The labels `fert_stress` and `man_apply` have no action branches. |
| Legacy phosphorus override and mass limits | Not an equation | **Not implemented**. The one-seventh nitrogen override and automatic per-event and annual nitrogen mass limits are absent. |

The daily HRU loop evaluates conditions and then executes actions for each attached automatic table. An action runs when at least one matching alternative marks its outcome active. The nutrient-stress branches compare the mean with the literal condition limit. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109), [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L87-L119).

[conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L92-L102)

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

The `fertilize` and `manure` actions use the configured product rate. The fertilizer action selects soil or wetland placement. The manure action calls the soil manure routine and then invokes the salt and constituent routines. The immediate-action counter starts at one, is compared with the integer value of the second action constant, and is incremented after execution. The automatic schedule resets the counter at year end. This limit counts executions per action. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L420), [hru_dtbl_actions_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_dtbl_actions_init.f90#L50-L53), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L203-L207).

For an explicit target different from the current HRU, the actions use the target for the counter and wetland test, but the nutrient routines take their HRU from the shared current index. The manure salt and constituent calls receive the target index explicitly. A split between receiving HRUs is a suspected bug. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L411), [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L44), [pl_fert_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert_wet.f90#L47), [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L50).

[actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L424-L427)

```fortran
          case ("fert_future")
            j = ob_cur
            ifrt = d_tbl%act(iac)%ob_num
            pcom(j)%fert_fut(ifrt)%day_fert = Int (d_tbl%act(iac)%const2)
```

The `fert_future` action uses the action object number as a slot index and stores the integer second constant as a day of year. Initialization fills slots sequentially from the table's future fertilizer rows. The HRU loop checks the stored day, calls the soil fertilizer routine with the stored rate, product and method, then clears the day. A later assignment to the same slot can replace the pending date. Two suspected bugs are visible in the source. The slot write has no bounds check, and initialization can allocate the same per-HRU array twice when multiple attached tables contain future fertilizer rows. [hru_dtbl_actions_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_dtbl_actions_init.f90#L55-L91), [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L192-L201).

#### Inputs used in automatic application

- HRU decision-table link: `auto_name` on management schedule. Input: [auto_name](../../../introduction-1/landuse-and-management/management.sch/auto_name.md)
- Stress condition selector and threshold: `var`, `obj_num`, `lim_const`. Input: [var](../../../introduction-1/decision-tables/lum.dtl/var.md), [obj_num](../../../introduction-1/decision-tables/lum.dtl/obj_num.md), [lim_const](../../../introduction-1/decision-tables/lum.dtl/lim_const.md)
- Alternative and action activation: `alt`, `outcome`. Input: [alt](../../../introduction-1/decision-tables/lum.dtl/alt.md), [outcome](../../../introduction-1/decision-tables/lum.dtl/outcome.md)
- Action type, product, and method: `act_typ`, `option`, `fp`. Input: [act_typ](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [option](../../../introduction-1/decision-tables/lum.dtl/option.md), [fp](../../../introduction-1/decision-tables/lum.dtl/fp.md)
- Application rate and count/date control: `const`, `const2`, `ob_num`. Input: [const](../../../introduction-1/decision-tables/lum.dtl/const.md), [const2](../../../introduction-1/decision-tables/lum.dtl/const2.md), [obj_num](../../../introduction-1/decision-tables/lum.dtl/obj_num-1.md)
- Soil placement fraction: `surf_frac`. Input: [surf_frac](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\overline{S}_{x}$ | Community mean compared with `lim_const` | Local value in `conditions` |
| $S_{x,i}$ | `pcom(j)%plstr(ipl)%strsn`, `%strsp` | See [Growth Constraints](../../section-5-land-cover-plant/actual-growth/growth-constraints/README.md) |

### Changes from SWAT 2009

SWAT 2009 forecast crop nitrogen removal, subtracted nitrogen already present in soil and plants, and used the deficit to calculate an application subject to nitrogen mass limits. SWAT+ decision tables specify a product rate and the conditions that trigger it. Phosphorus stress can be used explicitly as a decision criterion.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.8, Eqs. 6:1.8.1–6:1.8.6 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Arnold, J.G., K. Bieger, M.J. White, R. Srinivasan, J.D. Dunbar, and P.M. Allen. 2018. Use of decision tables to simulate management in SWAT+. _Water_ 10(6):713. [doi:10.3390/w10060713](https://doi.org/10.3390/w10060713).
