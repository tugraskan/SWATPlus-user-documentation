# Auto-Application of Irrigation

Automatic irrigation uses decision tables to decide when a hydrologic response unit (HRU) needs water. The rule can combine current crop or soil conditions with restrictions such as growing season, time since the previous application, or total irrigation already applied during the year.

A water-stress trigger compares the mean water-stress factor of the growing plants with a threshold. A lower factor indicates stronger water limitation.

$$
\overline{s}_{\mathrm{w}} = \frac{1}{N_{\mathrm{g}}}\sum_{i=1}^{N_{\mathrm{g}}} s_{\mathrm{w},i}
\qquad (N_{\mathrm{g}}>0) \qquad \text{6:2.1.4}
$$

where:

- $\overline{s}_{\mathrm{w}}$ is the mean water-stress factor (dimensionless).
- $N_{\mathrm{g}}$ is the number of growing plants.
- $i$ is the index of a growing plant.
- $s_{\mathrm{w},i}$ is the water-stress factor of growing plant $i$ (dimensionless).

The comparison uses a factor of one when no plants are growing.

A soil-water deficit trigger can compare profile water content with field capacity minus an allowable deficit.

$$
S < S_{\mathrm{FC}} - D_{\mathrm{lim}} \qquad \text{6:2.1.5}
$$

where:

- $S$ is the current profile water content (mm).
- $S_{\mathrm{FC}}$ is the profile water content at field capacity (mm).
- $D_{\mathrm{lim}}$ is the allowable deficit (mm).

This is one possible rule. A table can also compare soil water with a fraction of field capacity.

A triggered action can request a prescribed irrigation depth. A ponding rule can instead request the depth needed to reach a target once water falls below a minimum ponding depth.

$$
d_{\mathrm{req}} = d_{\mathrm{target}}-d_{\mathrm{pond}}
\qquad (d_{\mathrm{pond}} < d_{\mathrm{min}}) \qquad \text{6:2.1.6}
$$

where:

- $d_{\mathrm{req}}$ is the requested irrigation depth (mm).
- $d_{\mathrm{target}}$ is the target ponding depth (mm).
- $d_{\mathrm{pond}}$ is the current ponding depth (mm).
- $d_{\mathrm{min}}$ is the ponding depth that triggers irrigation (mm).

The ponding demand is zero at or above the trigger.

The requested depth is converted to a [volume](README.md) before it is compared with the supply. The irrigation method then controls how much of the depth is available to the soil or ponded water after application losses and runoff, as for a [scheduled event](manual-application-of-irrigation.md). A water source or allocation network can further restrict whether irrigation is supplied.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:2.1.4 Mean water-stress factor | $\overline{s}_{\mathrm{w}} = \frac{1}{N_{\mathrm{g}}}\sum_{i=1}^{N_{\mathrm{g}}} s_{\mathrm{w},i} \qquad (N_{\mathrm{g}}>0)$ | **Direct**. Averages only growing plants. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L70-L85) |
| 6:2.1.5 Soil water trigger | $S < S_{\mathrm{FC}} - D_{\mathrm{lim}}$ | **Modified**. Expressed through a field-capacity reference, subtraction and a less-than comparison. Other operators and references are available. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L310) |
| 6:2.1.6 Ponding demand | $d_{\mathrm{req}} = d_{\mathrm{target}}-d_{\mathrm{pond}} \qquad (d_{\mathrm{pond}} < d_{\mathrm{min}})$ | **Direct**. `irr_demand` produces zero at or above the trigger. The separate `irr_wallo` and `irrigate` ponding action branches compute a top-up when the table activates them. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L131-L141) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L249-L255) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L272-L278) |
| Stress factor of one with no growing plants | Not an equation | **Code-only safeguard**. Supplies a value when the average would have a zero denominator. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L79-L85) |
| Depth-to-volume conversion | Not an equation | **Direct**. Converts prescribed or ponding demand using HRU area. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L137-L145) |
| Net application and runoff | Not an equation | **Modified**. Net applied depth uses efficiency and runoff fraction. Runoff scaling and the depth source depend on the action. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L145-L151) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L249-L259) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L272-L282) |
| Availability and rate checks | Not an equation | **Code-only safeguard**. A direct withdrawal requires storage to exceed demand. Allocation uses strict comparisons and has the rate-limit reset gap described above. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L285-L338) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L50-L64) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L95) |
| Legacy automatic-irrigation operation and fixed parameter set | Not an equation | **Not implemented**. The management schedule invokes user-defined alternatives and actions. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) |

#### Triggers and application paths

The HRU evaluates automatic operations listed in its management schedule in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190). The `w_stress` condition averages the factors for growing plants and uses `1.` when none are growing. The `soil_water` condition can select field capacity, saturation or wilting point as the reference, apply the configured arithmetic operator, and compare the resulting target with profile storage. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L67-L85) [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L310)

For `irr_demand`, the regular action converts `const` from millimeters to cubic meters subject to the action-count check. With `file_pointer = "unlim"`, it computes application and runoff from the irrigation operation depth `amt_mm`. For an action named `ponding`, `const` and `const2` instead give the target and trigger depths. The stored ponding depth used for that comparison includes irrigation already applied that day. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L151)

[actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L135-L141)

```fortran
              wet_ob(j)%depth = wet_ob(j)%depth + irrig(j)%applied / 1000. !mm irrigation by wro already happend for today Jaehak 2023

              if (wet_ob(j)%depth*1000.<hru(j)%irr_hmin) then
                irrig(j)%demand = max(0.,d_tbl%act(iac)%const-wet_ob(j)%depth*1000.) * hru(j)%area_ha * 10.       ! m3 = mm * ha * 10.
              else
                irrig(j)%demand = 0.
              endif
```

The direct `irrigate` action uses the action depth, or target minus ponding depth, and can withdraw from an aquifer, channel or reservoir. Those finite-source branches cancel the event when storage is less than or equal to demand. With an allocation place of use, the delivery routine evaluates each HRU's irrigation table and tests the request against remaining supply and the cumulative daily rate limit. The direct `irrigate` and allocation `irr_wallo` actions compute the runoff term from depth times runoff fraction. The unlimited `irr_demand` application also multiplies its runoff term by efficiency. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L147-L151) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L282) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L285-L338) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L31-L64) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L95)

The allocation test also exposes a suspected bug in the current SWAT+ source. Actions can set applied depth and runoff before the cumulative demand check. The reset is inside that check, so the rate-limit failure path can leave those action values set even though it records no corresponding delivery. The available-water check also rejects exact equality. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L243-L259) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L45-L64) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L101)

Net applied irrigation enters first-layer infiltration on an ordinary HRU and ponded storage on an impounded HRU. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81)

The continuous paddy operation is a separate scheduled path. Once switched on, it tests ponding depth and reduces its requested top-up by the day's precipitation before wetland processing. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L347) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28)

#### Input parameter mapping

- HRU automatic decision-table link: `auto_name` on management schedule. Input: [auto_name](../../../../introduction-1/landuse-and-management/management.sch/auto_name.md)
- Condition and comparison threshold: `var`, `lim_var`, `lim_op`, `lim_const`, `alt`. Input: [var](../../../../introduction-1/decision-tables/lum.dtl/var.md), [lim_var](../../../../introduction-1/decision-tables/lum.dtl/lim_var.md), [lim_op](../../../../introduction-1/decision-tables/lum.dtl/lim_op.md), [lim_const](../../../../introduction-1/decision-tables/lum.dtl/lim_const.md), [alt](../../../../introduction-1/decision-tables/lum.dtl/alt.md)
- Irrigation action and control parameters: `act_typ`, `name` (`ponding` selects ponding logic), `const`, `const2`, `fp`. Input: [act_typ](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [name](../../../../introduction-1/decision-tables/lum.dtl/name.md), [const](../../../../introduction-1/decision-tables/lum.dtl/const.md), [const2](../../../../introduction-1/decision-tables/lum.dtl/const2.md), [fp](../../../../introduction-1/decision-tables/lum.dtl/fp.md)
- Operation depth, efficiency, and runoff ratio: `irrop_db%amt_mm`, `eff`, `surq`. Input: [name_irr](../../../../introduction-1/management-practices/irr.ops/name_irr.md), [irr_amt](../../../../introduction-1/management-practices/irr.ops/irr_amt.md), [irr_eff](../../../../introduction-1/management-practices/irr.ops/irr_eff.md), [surq_rto](../../../../introduction-1/management-practices/irr.ops/surq_rto.md)
- Allocation HRU table and POU rate limit: `dtbl_lum_j`, `rate_max`. Input: [dtbl_lum_j](../../../../introduction-1/water-allocation/water_hru_irr.wal/dtbl_lum_j.md), [rate_max](../../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\overline{s}_{\mathrm{w}}$ | `strs_sum` | Sum divided by the count in `conditions` |
| $s_{\mathrm{w},i}$ | `pcom(ob_num)%plstr(ipl)%strsw` | See [Water Stress](../../../section-5-land-cover-plant/actual-growth/growth-constraints/water-stress.md) |
| $N_{\mathrm{g}}$ | `pl_sum` | Plants with `gro == "y"` |
| $S$, $S_{\mathrm{FC}}$ (mm) | `soil(ob_num)%sw`, `soil(ob_num)%sumfc` | Profile totals |
| $D_{\mathrm{lim}}$ (mm) | `d_tbl%cond(ic)%lim_const` | [lim\_const](../../../../introduction-1/decision-tables/lum.dtl/lim_const.md) in `lum.dtl` |
| $d_{\mathrm{req}}$ (mm) | `irrig(j)%demand` | Multiplied by HRU area to give a volume |
| $d_{\mathrm{target}}$, $d_{\mathrm{min}}$ (mm) | `hru(j)%irr_hmax`, `hru(j)%irr_hmin` | [const](../../../../introduction-1/decision-tables/lum.dtl/const.md) and [const2](../../../../introduction-1/decision-tables/lum.dtl/const2.md) in `lum.dtl` |
| $d_{\mathrm{pond}}$ (mm) | `wet_ob(j)%depth*1000.` | Includes irrigation already applied that day |

### Changes from SWAT 2009

SWAT 2009 used a dedicated automatic-irrigation operation with a stress or deficit trigger and a maximum per-application depth. SWAT+ expresses the trigger and application through land-management decision tables and named irrigation operations. When water is allocated through a place of use, the application also depends on available supply and the delivery checks.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2.1.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Arnold, J.G., K. Bieger, M.J. White, R. Srinivasan, J.D. Dunbar, and P.M. Allen. 2018. Use of decision tables to simulate management in SWAT+. _Water_ 10(6):713. [doi:10.3390/w10060713](https://doi.org/10.3390/w10060713).
