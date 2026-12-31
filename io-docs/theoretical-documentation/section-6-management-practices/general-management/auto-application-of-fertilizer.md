# Auto-Application of Fertilizer

SWAT+ uses conditional decision tables rather than a fixed nitrogen-deficit formula to trigger automatic fertilizer and manure applications in a hydrologic response unit (HRU). Each alternative in a decision table can combine nutrient-stress thresholds with crop growth stage, calendar date, or other conditions; when all conditions in an alternative are satisfied, the assigned action applies a configured product rate or schedules a later fertilizer application.

Nitrogen- and phosphorus-stress conditions compare the equal-weighted mean nutrient growth factor of actively growing plants in the HRU against a threshold. A lower factor indicates stronger nutrient limitation. When no plants are currently growing, the mean defaults to zero:

$$
\overline{S}_{x} =
\begin{cases}
\dfrac{1}{n}\displaystyle\sum_{i=1}^{n} S_{x,i}, & n > 0,\\
0, & n = 0.
\end{cases}
$$

where:

* $\overline{S}_{x}$ is the HRU mean nutrient growth factor for nutrient $x$ (nitrogen or phosphorus; dimensionless),
* $S_{x,i}$ is the nutrient growth factor for actively growing plant $i$ (dimensionless), and
* $n$ is the number of actively growing plants in the HRU plant community.

Because the mean evaluates to zero when no plants are growing, a rule checking for a low stress factor can match on bare ground unless gated by an additional condition such as active growth or calendar timing. Once triggered, product mass is converted to soil nutrient additions as described in [Fertilizer Application](fertilizer-application.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Mean nutrient growth factor $\overline{S}_{x}$ | Unnumbered | Direct for `n_stress` and `p_stress` in [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L88-L119). |

#### Decision-table evaluation and actions

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L209) evaluates every automatic table attached to a schedule ([lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md)), and [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) runs each action enabled by at least one satisfied alternative.

[`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L92-L102)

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

The `p_stress` branch ([`#L105-L119`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L105-L119)) follows the identical pattern using `plstr(ipl)%strsp`.

Immediate `fertilize` and `manure` actions ([`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L421)) apply the product mass specified in `const` using `option` (product), `fp` (application method), and a per-action annual count limit in `const2` (`num_actions` initialized to `1` in [`hru_dtbl_actions_init.f90#L50-L53`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_dtbl_actions_init.f90#L50-L53) and reset at year-end in [`hru_control.f90#L204-L208`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L204-L208)). Deferred `fert_future` actions store the integer day of year from `const2` in slot `ob_num`, which `hru_control` executes and clears at [`#L192-L201`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L192-L201):

[`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L424-L427)

```fortran
          case ("fert_future")
            j = ob_cur
            ifrt = d_tbl%act(iac)%ob_num
            pcom(j)%fert_fut(ifrt)%day_fert = Int (d_tbl%act(iac)%const2)
```

Suspected defects logged in [Model issues](../../../../MODEL_ISSUES.md): for explicit target HRUs other than `ihru`, `actions` uses `j` for the counter and wetland check while `pl_fert` ([`#L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L44)), `pl_fert_wet` ([`#L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert_wet.f90#L47)), and `pl_manure` read `ihru` (while `salt_fert`/`cs_fert` receive `j` explicitly); `fert_future` has no bounds check on `ifrt`; and [`hru_dtbl_actions_init.f90#L55-L91`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_dtbl_actions_init.f90#L55-L91) can allocate `pcom(ihru)%fert_fut` more than once if multiple attached tables contain `fert_future` rows.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\overline{S}_{x}$ | `strs_sum` | Equal-weighted mean in [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L92-L119) |
| $S_{x,i}$ | `pcom(ob_num)%plstr(ipl)%strsn` or `%strsp` | Daily plant N or P stress factor (`0`–`1`) |
| $n$ | `pl_sum` | Count of community plants with `gro == "y"` |

### Changes from SWAT 2009

* Replaces SWAT 2009's yield-forecast and nitrogen-deficit formulas (Equations 6:1.8.1–6:1.8.6), per-event and annual nitrogen mass limits, and the $1/7$ phosphorus-stress override with flexible decision-table rules specifying explicit product rates and per-action annual count limits.
* Adds explicit phosphorus-stress conditions and deferred future-date fertilizer actions.

Table 6:1-8: SWAT 2009 auto-fertilization variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-8 image).

| SWAT 2009 variable | SWAT+ equivalent | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC`, `MGT_OP = 11` (`.mgt`) | Decision-table condition and `fertilize` / `manure` / `fert_future` action | `lum.dtl` attached via `management.sch` |
| `AFERT_ID`, `AFRT_SURFACE` (`.mgt`) | `option` (product), `fp` (application method) | `lum.dtl`, [chem_app.ops](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) |
| `AUTO_NSTRS` (`.mgt`) | `var = n_stress` (and `p_stress`), `lim_const` | `lum.dtl` (`conditions`) |
| `AUTO_EFF`, `AUTO_NAPP`, `AUTO_NYR` (`.mgt`) | Explicit product rate `const` and annual action count `const2` | `lum.dtl` (`actions`) |
| `CNYLD`, `BIO_E`, `HVSTI` (`crop.dat`), `FMINN` (`fert.dat`) | Not used in automatic-rate sizing | Legacy deficit calculation removed |

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.8, Eqs. 6:1.8.1–6:1.8.6, Table 6:1-8, pp. 365–368. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=392)
