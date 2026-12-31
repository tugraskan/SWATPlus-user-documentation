# Planting/Beginning of Growing Season

The planting operation initiates active plant growth for a named member of a hydrologic response unit's (HRU) plant community. It can designate the planting date for annual crops or the start of spring growth for land covers that require several years to reach maturity, such as forests and orchards. The event can be triggered by a calendar date, a heat-unit threshold, or conditions in a decision table.

If the selected plant is already marked as growing, the planting operation is skipped for that plant. To plant a new crop in the same slot, the previous stand must first be ended with a kill or harvest-and-kill operation. Other members of the plant community can remain active when the selected plant is established.

The heat-unit requirement for maturity is prepared when the plant community is initialized and represents the thermal time available over the expected growing period. For transplanted stands, total heat units to maturity correspond to the period from transplanting to maturity rather than from seed germination. SWAT+ tracks the fraction of maturity heat units accumulated during growth separately from the base-zero thermal fraction used to time scheduled operations before growth begins; see [Heat Units](../../section-5-land-cover-plant/growth-cycle/heat-units/README.md) for the thermal-time equations.

Initial plant community inputs describe the vegetation present at simulation start. An initially growing plant begins with leaf area index capped at the species maximum, whereas an inactive plant begins with zero leaf area index:

$$
LAI_{0} =
\begin{cases}
\min(LAI_{\text{init}},\,LAI_{\text{max}}), & \text{if initially growing},\\
0, & \text{otherwise}.
\end{cases}
$$

where:

* $LAI_{0}$ is the leaf area index assigned at community initialization ($\text{m}^{2}\text{/m}^{2}$),
* $LAI_{\text{init}}$ is the initial leaf area index supplied for the plant ($\text{m}^{2}\text{/m}^{2}$), and
* $LAI_{\text{max}}$ is the species maximum potential leaf area index ($\text{m}^{2}\text{/m}^{2}$).

When a plant is established by transplanting, the transplant record supplies accumulated heat units, initial biomass, and optionally plant population. When a positive plant population is provided, SWAT+ scales the potential maximum leaf area index along a logistic population curve:

$$
LAI_{\text{pot}} =
\begin{cases}
LAI_{\text{max}}, & P_{\text{trans}} < 10^{-6},\\
\dfrac{LAI_{\text{max}}\,P_{\text{trans}}}{P_{\text{trans}} + \exp(s_1 - s_2\,P_{\text{trans}})}, & P_{\text{trans}} \ge 10^{-6}.
\end{cases}
$$

where:

* $LAI_{\text{pot}}$ is the population-adjusted potential maximum leaf area index ($\text{m}^{2}\text{/m}^{2}$),
* $LAI_{\text{max}}$ is the species maximum potential leaf area index ($\text{m}^{2}\text{/m}^{2}$),
* $P_{\text{trans}}$ is the transplant plant population ($\text{plants/m}^{2}$), and
* $s_1, s_2$ are the fitted dimensionless shape parameters of the leaf-area population curve.

Curve number adjustments are handled by separate management operations rather than inside the planting operation itself.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Initial community LAI cap | Unnumbered | Direct assignment at community initialization in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L308-L314). |
| Transplant potential maximum LAI | Unnumbered | Direct population-curve scaling in [`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L47-L53). |

#### Community and maturity initialization

[`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L64-L101) allocates the plant arrays for the configured community ([plnt_com](../../../introduction-1/landuse-and-management/landuse.lum/plnt_com.md) in `landuse.lum`). When `days_mat` is near zero (`abs(days_mat) < 1.e-6`), [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L156-L167) sets `phumat` to 95% of the annual positive base-temperature excess computed from monthly normals; when `days_mat > 0`, [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L172-L209) estimates a planting day at 15% of annual base-zero heat units for listed annual and perennial types and sums positive temperature excess through maturity ([`#L243-L263`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L243-L263)). In the negative `days_mat` branch, [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L168-L170) negates the stored `phumat` (whose declared initial value in [`plant_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_module.f90#L48) is `0.`) instead of converting the input value. Community initialization copies initial heat-unit progress, biomass, and capped LAI from `plant.ini` (gated by [lc_status](../../../introduction-1/landuse-and-management/plant.ini/lc_status.md)), and [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L61-L65) sums LAI across community members daily.

[`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L308-L314)

```fortran
          if (pcomdb(icom)%pl(ipl)%igro == "y") then
            pcom(j)%plg(ipl)%lai = amin1 (pcomdb(icom)%pl(ipl)%lai, pldb(idp)%blai)
          else
            pcom(j)%plg(ipl)%lai = 0.
          end if
          pcom(j)%laimx_sum = pcom(j)%laimx_sum + pldb(idp)%blai
          pl_mass(j)%tot(ipl)%m = pcomdb(icom)%pl(ipl)%bioms
```

#### Scheduled planting, decision-table planting, and transplanting

[`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L85) triggers scheduled entries by calendar date or positive heat-unit threshold. For `plnt`, [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L86-L110) matches `op_data1` ([op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md)) to a community member and, when `gro == "n"`, sets `gro = "y"` and `idorm = "n"` and calls `mgt_plantop`. The reset clears accumulated heat-unit fraction, plant masses, seasonal ET, stress, and previous LAI (`olai`), but leaves current `lai` and `phumat` unchanged:

[`mgt_plantop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_plantop.f90#L48-L64)

```fortran
      pcom(j)%plcur(ipl)%gro = "y"
      pcom(j)%plcur(ipl)%idorm = "n"
      pcom(j)%plcur(ipl)%phuacc = 0.
      pl_mass(j)%tot(ipl) = orgz
      pl_mass(j)%ab_gr(ipl) = orgz
      pl_mass(j)%leaf(ipl) = orgz
      pl_mass(j)%stem(ipl) = orgz
      pl_mass(j)%seed(ipl) = orgz
      pl_mass(j)%root(ipl) = orgz
      pcom(j)%plg(ipl)%plet = 0.
      pcom(j)%plg(ipl)%plpet = 0.
      pcom(j)%plg(ipl)%laimxfr = 0.
      pcom(j)%plg(ipl)%hi_adj = 0.
      pcom(j)%plg(ipl)%olai = 0.
      pcom(j)%plg(ipl)%dphu = 0.
      pl_mass(j)%root(ipl)%m = 0.
      pcom(j)%plstr(ipl) = plstrz
```

In [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L454-L514), decision-table `plant` actions substitute scheduled crop names for generic `pl_hv_summer1`, `pl_hv_winter1`, or `pl_hv_summer2` tables and set `gro = "y"` and `idorm = "n"` without calling `mgt_plantop`. The action also increments `num_actions` without checking it against `const2` (floored at `1.` in [`dtbl_lum_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L95-L99)), so an eligible rule can replant after a kill.

Scheduled transplanting checks `mgt%op3 > 1.e-6` ([op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md)) and looks up `op_data2` ([op_data2](../../../introduction-1/landuse-and-management/management.sch/op_data2.md)) in `transpl` (ignoring the `op4` index resolved in [`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L62-L68)); because local `itr = 0` in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L59-L60) retains its value across calls and `!itr = 0` is commented out at [`#L100`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L99-L110), a later scheduled planting can reuse a prior transplant index. Decision-table transplanting resolves `fp` into `act_app` in [`dtbl_lum_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L105-L112).

[`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L24-L44) copies [phuacc](../../../introduction-1/landuse-and-management/transplant.ops/phuacc.md) and [bioms](../../../introduction-1/landuse-and-management/transplant.ops/bioms.md) from [transplant.ops](../../../introduction-1/landuse-and-management/transplant.ops/README.md) while leaving the direct [lai](../../../introduction-1/landuse-and-management/transplant.ops/lai.md) assignment commented out at [`#L31`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L31). Lines 36–44 contain a suspected defect: line 40 multiplies `pl_mass(j)%tot(ipl)%m` by `pcom(j)%plm(ipl)%n_fr` before lines 41–44 assign `n_fr`, and neither `mgt_transplant` nor `pl_partition` (`inits == 1`, [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L182-L189)) assigns `pl_mass(j)%tot(ipl)%p`. Lines 47–53 scale potential maximum LAI by transplant population:

[`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L47-L53)

```fortran
      if (transpl(itrans)%pop < 1.e-6) then
        laimx_pop = pldb(idp)%blai
      else
        xx = transpl(itrans)%pop
        laimx_pop = pldb(idp)%blai * xx / (xx + exp(plcp(idp)%popsc1 - plcp(idp)%popsc2 * xx))
      end if
      pcom(j)%plcur(ipl)%lai_pot = laimx_pop
```

Separate curve number operations update `cn2` and bound it to `35.`–`95.` in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L453-L458) and [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1285-L1292). When `plnt_com = null`, [`landuse_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L143-L145) allows no community and [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L64-L68) skips plant-array allocation, so scheduled operations in [`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L75) or `mgt_out.txt` logging in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L766-L770) access unallocated plant arrays. These defects are logged in [Model issues](../../../../MODEL_ISSUES.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $LAI_{0}$ | `pcom(j)%plg(ipl)%lai` | Assigned in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L308-L312) when [lc_status](../../../introduction-1/landuse-and-management/plant.ini/lc_status.md) is `"y"` |
| $LAI_{\text{init}}$ | `pcomdb(icom)%pl(ipl)%lai` | [lai_init](../../../introduction-1/landuse-and-management/plant.ini/lai_init.md) in `plant.ini` |
| $LAI_{\text{max}}$ | `pldb(idp)%blai` | [lai_pot](../../../introduction-1/databases/plants.plt/untitled-15.md) in `plants.plt` |
| $LAI_{\text{pot}}$ | `pcom(j)%plcur(ipl)%lai_pot` | Assigned in [`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L47-L53) |
| $P_{\text{trans}}$ | `transpl(itrans)%pop` | [pop](../../../introduction-1/landuse-and-management/transplant.ops/pop.md) in `transplant.ops` |
| $s_1, s_2$ | `plcp(idp)%popsc1`, `plcp(idp)%popsc2` | Fitted from `plnt_pop1`/`frac_lai1` and `plnt_pop2`/`frac_lai2` in [plants.plt](../../../introduction-1/databases/plants.plt/README.md) |

### Changes from SWAT 2009

* Checks the selected crop's growth flag within a multi-species plant community rather than testing a single HRU-wide land-cover flag.
* Prepares maturity heat units during community initialization instead of reading them on each planting operation line, and moves curve number updates into separate operations.
* Replaces direct transplant leaf area index assignment with population-based scaling of maximum potential leaf area index, and omits planting-line biomass and harvest-index targets.

Table 6:1-1: SWAT 2009 planting variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-1 image).

| SWAT 2009 variable (`.mgt`) | SWAT+ field | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC` | `mon`/`day` or `hu_sch` | `management.sch` (`mgt_operatn`) |
| `MGT_OP = 1` | `op_typ = plnt` (or `plant` action) | `management.sch` or `lum.dtl` |
| `HEAT UNITS` (`PHU`) | `pcom(j)%plcur(ipl)%phumat` | Derived at initialization from `days_mat` and `tmp_base` in [plants.plt](../../../introduction-1/databases/plants.plt/README.md) |
| `PLANT_ID` | `op_data1` (or `option`) | [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md) matching `plant.ini` |
| `HI_TARG`, `BIO_TARG` | Not present on planting operations | Handled outside planting |
| `LAI_INIT` (transplant) | `transpl%lai` (commented out) | [lai](../../../introduction-1/landuse-and-management/transplant.ops/lai.md) in `transplant.ops` |
| `BIO_INIT` (transplant) | `transpl%bioms` | [bioms](../../../introduction-1/landuse-and-management/transplant.ops/bioms.md) in `transplant.ops` |
| `CNOP` | Separate `cnup` / `cn_update` operation | `management.sch` or `lum.dtl` |
| `IGRO` (initial) | `pcomdb%pl%igro` | [lc_status](../../../introduction-1/landuse-and-management/plant.ini/lc_status.md) in `plant.ini` |
| `LAI_INIT` (initial) | `pcomdb%pl%lai` | [lai_init](../../../introduction-1/landuse-and-management/plant.ini/lai_init.md) in `plant.ini` |
| `BIO_MS` (initial) | `pcomdb%pl%bioms` | [bm_init](../../../introduction-1/landuse-and-management/plant.ini/bm_init.md) in `plant.ini` |
| `PHU` (initial) | `pcomdb%pl%phuacc` (fraction) | [phu_init](../../../introduction-1/landuse-and-management/plant.ini/phu_init.md) in `plant.ini` |

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.1, Table 6:1-1, pp. 356–357. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=383)
