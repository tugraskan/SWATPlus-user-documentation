# Auto-Application of Fertilizer

SWAT+ uses decision tables to trigger fertilizer and manure applications in a hydrologic response unit (HRU). An alternative can combine a nutrient stress threshold with crop growth stage, time of year, or other conditions. When all required conditions are satisfied, the associated action applies a specified amount of product or schedules a later fertilizer application.

Nitrogen and phosphorus stress conditions compare the mean nutrient growth factor of actively growing plants with a threshold. A lower factor indicates stronger nutrient limitation. Each growing plant contributes equally.

$$\overline{S}_{x} = \begin{cases}
\displaystyle\frac{1}{n}\sum_{i=1}^{n} S_{x,i} & n>0\\
0 & n=0
\end{cases}$$

where $\overline{S}_{x}$ is the HRU mean nutrient growth factor (dimensionless), $S_{x,i}$ is the growth factor for plant $i$ (dimensionless), $x$ identifies nitrogen or phosphorus, and $n$ and $i$ are the count and index of growing plants. A rule that checks for a low factor can match on bare ground because the mean defaults to zero when no plants are growing.

See [Fertilizer Application](fertilizer-application.md) for the conversion from the applied product mass to nutrient additions.

### Source Code Implementation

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

| Input | How SWAT+ uses it |
| --- | --- |
| [Automatic table attachment](../../../introduction-1/landuse-and-management/management.sch/auto_name.md) | Identifies the land-use management table evaluated for the HRU. |
| [Condition variable](../../../introduction-1/decision-tables/lum.dtl/var.md), [condition object number](../../../introduction-1/decision-tables/lum.dtl/obj_num.md), [limit](../../../introduction-1/decision-tables/lum.dtl/lim_const.md) | Select nitrogen or phosphorus stress, identify the HRU and supply the threshold. Object number zero uses the current HRU. |
| [Alternative](../../../introduction-1/decision-tables/lum.dtl/alt.md), [action outcome](../../../introduction-1/decision-tables/lum.dtl/outcome.md) | Specify the comparison and which matching alternatives activate the action. |
| [Action type](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [product](../../../introduction-1/decision-tables/lum.dtl/option.md), [method](../../../introduction-1/decision-tables/lum.dtl/fp.md) | Select the operation, product and chemical application method. |
| [Application rate](../../../introduction-1/decision-tables/lum.dtl/const.md), [second constant](../../../introduction-1/decision-tables/lum.dtl/const2.md), [action object number](../../../introduction-1/decision-tables/lum.dtl/obj_num-1.md) | Supply kg product/ha and an immediate-action count limit or future day of year. For future fertilizer, the action object number identifies the slot. |
| [Surface fraction](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) | Partitions soil applications between the surface and the next layer. |

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Mean nitrogen or phosphorus growth factor and zero-growing-plant branch | Direct | [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L87-L119) averages growing plants and compares zero when none are growing. |
| Conditional trigger and product rate | Modified | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L420) use matching alternatives and configured rates. The action names are `fertilize` and `manure`, with `n_stress` and `p_stress` conditions. |
| Per-action count limit | Direct | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L370-L395) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L403-L420) implement a count limit, with initialization and annual reset in [hru_dtbl_actions_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_dtbl_actions_init.f90#L50-L53) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L203-L207). |
| Deferred fertilizer application | Direct | [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L424-L427) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L192-L201) store, execute and clear the event, subject to the slot caveats above. |
| 6:1.8.1–6:1.8.6 | Not implemented | The legacy yield estimate, harvest update, nitrogen deficit and conversion of a calculated nitrogen amount to product mass are absent from these actions. The labels `fert_stress` and `man_apply` have no action branches. |
| Legacy phosphorus override and mass limits | Not implemented | The one-seventh nitrogen override and automatic per-event and annual nitrogen mass limits are absent. |

### Changes from SWAT 2009

SWAT 2009 forecast crop nitrogen removal, subtracted nitrogen already present in soil and plants, and used the deficit to calculate an application subject to nitrogen mass limits. SWAT+ decision tables specify a product rate and the conditions that trigger it. Phosphorus stress can be used explicitly as a decision criterion.

### Related literature

- **Tier A (primary checked).** Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, section 6:1.8, pp. 365–368, gives the legacy yield and deficit equations. This report is listed in [References](../../references.md). [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=392)
- **Tier D (SWAT+ module paper).** Arnold et al. (2018), *Use of Decision Tables to Simulate Management in SWAT+*, section 2.1, describes conditions, alternatives, action outcomes and fertilizer application amounts. The shared reference list lacks this article. [Water 10, 713](https://doi.org/10.3390/w10060713)
