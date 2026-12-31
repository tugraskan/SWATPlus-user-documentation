# Auto-Application of Irrigation

Automatic irrigation uses decision tables to determine when a hydrologic response unit (HRU) needs water. Rules can combine current crop or soil conditions with timing or annual application restrictions such as growing-season status, days since the previous event, or cumulative irrigation applied during the year.

A water-stress trigger compares the mean water-stress factor of all growing plants against a threshold, where a lower factor indicates stronger water limitation:

$$
\overline{s}_{\text{w}} = \frac{1}{N_{\text{g}}}\sum_{i=1}^{N_{\text{g}}} s_{\text{w},i}
\qquad (N_{\text{g}} > 0)
$$

where:

* $\overline{s}_{\text{w}}$ is the mean plant water-stress factor (dimensionless),
* $s_{\text{w},i}$ is the water-stress factor for growing plant $i$ (dimensionless), and
* $N_{\text{g}}$ is the number of growing plants on the HRU.

When no plants are growing ($N_{\text{g}} = 0$), the comparison uses a stress factor of 1.

A soil-water deficit trigger can compare total profile soil water with a reference storage such as field capacity minus an allowable deficit (other reference states such as saturation or wilting point and other arithmetic operators are also supported):

$$
S < S_{\text{FC}} - D_{\text{lim}}
$$

where:

* $S$ is the current profile soil water content (mm),
* $S_{\text{FC}}$ is the profile soil water content at field capacity (mm), and
* $D_{\text{lim}}$ is the allowable soil water deficit (mm).

A triggered action can request a prescribed irrigation depth, or a ponding rule can request the top-up depth needed to reach a target ponding depth once water falls below a minimum trigger depth:

$$
d_{\text{req}} = \max\!\left(0,\, d_{\text{target}} - d_{\text{pond}}\right)
\qquad (d_{\text{pond}} < d_{\text{min}})
$$

where:

* $d_{\text{req}}$ is the requested irrigation depth (mm),
* $d_{\text{target}}$ is the target ponding depth (mm),
* $d_{\text{pond}}$ is the current ponding depth (mm), and
* $d_{\text{min}}$ is the minimum ponding depth that triggers irrigation (mm).

When $d_{\text{pond}} \ge d_{\text{min}}$, the ponding demand is zero. Depth-to-volume conversion ($10\,\text{m}^3$ per mm-ha) follows [paddy operations](../../general-management/paddy-operations.md), and application efficiency and surface runoff partitioning of the applied depth follow [manual application of irrigation](manual-application-of-irrigation.md). Water sources and allocation networks can further restrict whether requested water is supplied.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Mean growing-plant water stress $\overline{s}_{\text{w}}$ | Unnumbered | Direct in [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L67-L85); defaults to `1.` when no plants are growing. |
| Soil-water deficit trigger $S < S_{\text{FC}} - D_{\text{lim}}$ | Unnumbered | Modified in [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L310); generalizes reference (`wp`, `fc`, `ul`) and arithmetic operator (`*`, `+`, `-`, `/`). |
| Ponding demand trigger $d_{\text{req}}$ | Unnumbered | Direct for `irr_demand` `ponding` in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L131-L141); does not subtract daily rainfall (unlike `wet_irrp`). |

#### Triggers, application paths, and allocation checks

Each day, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) iterates through the HRU's automatic decision tables, calling `conditions` and `actions`. In [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L67-L85), `w_stress` averages `strsw` across growing plants and substitutes `1.` when none are growing:

[`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L71-L85)

```fortran
          pl_sum = 0
          strs_sum = 0.
          do ipl = 1, pcom(ob_num)%npl
            if (pcom(ob_num)%plcur(ipl)%gro == "y") then
              pl_sum = pl_sum + 1
              strs_sum = strs_sum + pcom(ob_num)%plstr(ipl)%strsw
            end if
          end do
          if (pl_sum > 0) then
            strs_sum = strs_sum / pl_sum
          else
            strs_sum = 1.
          end if

          call cond_real (ic, strs_sum, d_tbl%cond(ic)%lim_const, idtbl)
```

For `soil_water`, [`conditions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L310) selects `0.` (`wp`), `sumfc` (`fc`), or `sumul` (`ul`), applies `lim_op` with `lim_const`, and compares `soil(ob_num)%sw` against that target.

In [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L126-L168), `irr_demand` handles two modes. When `name == 'ponding'`, `const` sets `irr_hmax` and `const2` sets `irr_hmin` (after [`dtbl_lum_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L97) clamps every action's `const2` to at least `1.`), and `irrig(j)%demand` is computed after adding today's `irrig(j)%applied / 1000.` into `wet_ob(j)%depth`:

[`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L131-L141)

```fortran
            if (d_tbl%act(iac)%name=='ponding') then !irrigation demand calculated by paddy/wetland ponding depth requirements Jaehak 2023
              hru(j)%irr_hmax = d_tbl%act(iac)%const !mm target ponding depth
              hru(j)%irr_hmin = d_tbl%act(iac)%const2 !mm threshold ponding depth for irrigation

              wet_ob(j)%depth = wet_ob(j)%depth + irrig(j)%applied / 1000. !mm irrigation by wro already happend for today Jaehak 2023

              if (wet_ob(j)%depth*1000.<hru(j)%irr_hmin) then
                irrig(j)%demand = max(0.,d_tbl%act(iac)%const-wet_ob(j)%depth*1000.) * hru(j)%area_ha * 10.       ! m3 = mm * ha * 10.
              else
                irrig(j)%demand = 0.
              endif
```

Otherwise, `irr_demand` converts `const` (mm) to volume (`m3`), and when `file_pointer == "unlim"`, sets `irrig(j)%applied` and `irrig(j)%runoff` from `irrop_db(irrop)%amt_mm`, multiplying runoff by `eff` (`amt_mm * eff * surq`, [`actions.f90#L148-L151`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L148-L151)). By contrast, `irr_wallo` ([`actions.f90#L243-L260`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L243-L260)) and direct `irrigate` ([`actions.f90#L263-L345`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L263-L345)) compute runoff from depth times `surq` without `eff`. Direct `irrigate` withdraws from `aqu`, `cha`/`sdc`, or `res` only when source storage strictly exceeds demand (`>`), canceling the event otherwise.

Under water allocation, [`wallo_pou_deliv.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L36-L101) evaluates each HRU's decision table before checking the cumulative daily rate limit (`pou(ipou)%demand < pou(ipou)%rate_max * 86400.`) and strict supply bounds (`1.e-6 < irrig(j)%demand < wallo_avail%flo`). Net applied water enters soil infiltration on ordinary HRUs ([`swr_percmain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L71-L75)) and ponded storage on wetland/paddy HRUs ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81)). The separate continuous paddy trigger runs in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L328-L332) and [`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28), subtracting daily precipitation from the top-up depth.

Several suspected defects affecting these paths are recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md): `irr_demand` never increments `num_actions` for `const2` and logs `IRRIG_trn` without setting `irrop` ([`actions.f90#L143-L167`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L143-L167)); `irr_demand` `unlim` scales runoff by `eff` while `irr_wallo`/`irrigate` do not, `ponding` mutates `wet_ob(j)%depth` in place, reservoir `irrigate` leaves `cs_irr`/`res_water` constituent withdrawal commented out ([`actions.f90#L339-L340`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L339-L340)), and `dtbl_lum_read` clamps `const2` to at least `1.`; and in [`wallo_pou_deliv.f90#L50-L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L50-L95), the zeroing reset lies inside the daily rate-limit check so a rate-limit failure can leave `irrig` fields populated.

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| HRU automatic decision-table link | `auto_name` on management schedule | Input ([auto_name](../../../../introduction-1/landuse-and-management/management.sch/auto_name.md)) |
| Condition and comparison threshold | `var`, `lim_var`, `lim_op`, `lim_const`, `alt` | Input ([var](../../../../introduction-1/decision-tables/lum.dtl/var.md), [lim_var](../../../../introduction-1/decision-tables/lum.dtl/lim_var.md), [lim_op](../../../../introduction-1/decision-tables/lum.dtl/lim_op.md), [lim_const](../../../../introduction-1/decision-tables/lum.dtl/lim_const.md), [alt](../../../../introduction-1/decision-tables/lum.dtl/alt.md)) |
| Irrigation action and control parameters | `act_typ`, `name` (`ponding` selects ponding logic), `const`, `const2`, `fp` | Input ([act_typ](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [name](../../../../introduction-1/decision-tables/lum.dtl/name.md), [const](../../../../introduction-1/decision-tables/lum.dtl/const.md), [const2](../../../../introduction-1/decision-tables/lum.dtl/const2.md), [fp](../../../../introduction-1/decision-tables/lum.dtl/fp.md)) |
| Operation depth, efficiency, and runoff ratio | `irrop_db%amt_mm`, `eff`, `surq` | Input ([name_irr](../../../../introduction-1/management-practices/irr.ops/name_irr.md), [irr_amt](../../../../introduction-1/management-practices/irr.ops/irr_amt.md), [irr_eff](../../../../introduction-1/management-practices/irr.ops/irr_eff.md), [surq_rto](../../../../introduction-1/management-practices/irr.ops/surq_rto.md)) |
| Allocation HRU table and POU rate limit | `dtbl_lum_j`, `rate_max` | Input ([dtbl_lum_j](../../../../introduction-1/water-allocation/water_hru_irr.wal/dtbl_lum_j.md), [rate_max](../../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md)) |

### Changes from SWAT 2009

* SWAT 2009 used a dedicated automatic-irrigation operation line in the management file with a stress or deficit trigger (`WSTRS_ID`, `AUTO_WSTR`) and fixed efficiency and runoff parameters.
* SWAT+ expresses triggers, ponding rules, application limits, and water-source requests through land-management decision tables, named irrigation operations, and optional water-allocation places of use.
* Legacy SWAT 2009 irrigation variables from Table 6:2-1 (Neitsch et al., 2011, p. 376) are preserved below for reference:

| Variable Name | Definition | Input File |
| --- | --- | --- |
| *Variables in irrigation operation line:* | | |
| MONTH/DAY or HUSC | Timing of irrigation operation | .mgt |
| MGT_OP | Operation code (2 for irrigation operation) | .mgt |
| IRR_AMT | Depth of irrigation water applied on HRU (mm) | .mgt |
| IRR_EFM | Irrigation efficiency for manual operation (0–1) | .mgt |
| IRR_SQ | Irrigation surface runoff ratio for manual operation (0–1) | .mgt |
| *Variables in first section of .mgt file:* | | |
| IRRSC | Type of water body from which irrigation water is obtained | .mgt |
| IRRNO | Source location | .mgt |
| FLOWMIN | Minimum in-stream flow (m³/s) | .mgt |
| DIVMAX | Maximum daily irrigation diversion (mm or 10⁴ m³) | .mgt |
| FLOWFR | Fraction of available flow allowed to be used for irrigation | .mgt |
| *Variables in auto-irrigation operation line:* | | |
| MONTH/DAY or HUSC | Initialization of auto-irrigation | .mgt |
| MGT_OP | Operation code (10 for auto-irrigation) | .mgt |
| WSTRS_ID | Auto-irrigation trigger (0 for plant water stress; 1 for soil water deficit) | .mgt |
| AUTO_WSTR | Water stress that triggers irrigation | .mgt |
| IRR_EFF | Irrigation efficiency for auto-irrigation operation (labeled "manual operation" in TR-406; 0–1) | .mgt |
| IRR_ASQ | Irrigation surface runoff ratio for auto-irrigation operation (labeled "manual operation" in TR-406; 0–1) | .mgt |

### Related literature

* Neitsch et al. (2011), Section 6:2.1.2 and Table 6:2-1, p. 376, describes the legacy trigger and application settings in prose (no numbered equations). Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, p. 376](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=403).
* Arnold et al. (2018), *Water* 10(6):713, describes decision-table management in SWAT+ (included in the [theory references](../../../references.md)). [Use of Decision Tables to Simulate Management in SWAT+](https://doi.org/10.3390/w10060713).
