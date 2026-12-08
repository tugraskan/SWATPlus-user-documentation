# Auto-Application of Irrigation

Automatic irrigation uses decision tables to decide when a hydrologic response unit (HRU) needs water. The rule can combine current crop or soil conditions with restrictions such as growing season, time since the previous application, or total irrigation already applied during the year.

A water-stress trigger compares the mean water-stress factor of the growing plants with a threshold. A lower factor indicates stronger water limitation.

$$
\overline{s}_{\mathrm{w}} = \frac{1}{N_{\mathrm{g}}}\sum_{i=1}^{N_{\mathrm{g}}} s_{\mathrm{w},i}
\qquad (N_{\mathrm{g}}>0)
$$

where $\overline{s}_{\mathrm{w}}$ is the mean dimensionless water-stress factor, $s_{\mathrm{w},i}$ is the dimensionless factor for growing plant $i$, and $N_{\mathrm{g}}$ is the number of growing plants. The comparison uses a factor of one when no plants are growing.

A soil-water deficit trigger can compare profile water content with field capacity minus an allowable deficit.

$$
S < S_{\mathrm{FC}} - D_{\mathrm{lim}}
$$

where $S$ is current profile water content, $S_{\mathrm{FC}}$ is profile water content at field capacity, and $D_{\mathrm{lim}}$ is the allowable deficit, all in millimetres of water. This is one possible rule. A table can also compare soil water with a fraction of field capacity.

A triggered action can request a prescribed irrigation depth. A ponding rule can instead request the depth needed to reach a target once water falls below a minimum ponding depth.

$$
d_{\mathrm{req}} = \max(0,\,d_{\mathrm{target}}-d_{\mathrm{pond}})
\qquad (d_{\mathrm{pond}} < d_{\mathrm{min}})
$$

where $d_{\mathrm{req}}$ is the requested irrigation depth, $d_{\mathrm{target}}$ is target ponding depth, $d_{\mathrm{pond}}$ is current ponding depth, and $d_{\mathrm{min}}$ is the irrigation trigger depth, all in millimetres. The ponding demand is zero at or above the trigger.

$$
V_{\mathrm{req}} = 10 A d_{\mathrm{req}}
$$

where $V_{\mathrm{req}}$ is the requested volume for the application (m³), $A$ is HRU area (ha), and $d_{\mathrm{req}}$ is the requested depth (mm). One millimetre over a hectare is 10 m³.

The irrigation method controls how much of the action depth is available to the soil or ponded water after application losses and runoff.

$$
d_{\mathrm{app}} = d_{\mathrm{act}}\,\eta (1-f_{\mathrm{r}})
$$

where $d_{\mathrm{app}}$ is the depth remaining for infiltration or ponding (mm), $d_{\mathrm{act}}$ is the depth used by the application action (mm), $\eta$ is the dimensionless application efficiency, and $f_{\mathrm{r}}$ is the dimensionless runoff fraction. A water source or allocation network can further restrict whether irrigation is supplied.

### Source Code Implementation

#### Triggers and application paths

The HRU evaluates automatic operations listed in its management schedule in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190). The `w_stress` condition averages the factors for growing plants and uses `1.` when none are growing. The `soil_water` condition can select field capacity, saturation or wilting point as the reference, apply the configured arithmetic operator, and compare the resulting target with profile storage. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L67-L85) [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L310)

For `irr_demand`, the regular action converts `const` from millimetres to cubic metres subject to the action-count check. With `file_pointer = "unlim"`, it computes application and runoff from the irrigation operation depth `amt_mm`. For an action named `ponding`, `const` and `const2` instead give the target and trigger depths. The stored ponding depth used for that comparison includes irrigation already applied that day. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L151)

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

The allocation test also exposes a suspected bug in `43ce5456`. Actions can set applied depth and runoff before the cumulative demand check. The reset is inside that check, so the rate-limit failure path can leave those action values set even though it records no corresponding delivery. The available-water check also rejects exact equality. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L243-L259) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L45-L64) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L101)

Net applied irrigation enters first-layer infiltration on an ordinary HRU and ponded storage on an impounded HRU. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L75) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81)

The continuous paddy operation is a separate scheduled path. Once switched on, it tests ponding depth and reduces its requested top-up by the day's precipitation before wetland processing. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L347) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28)

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [Automatic table name](../../../../introduction-1/landuse-and-management/management.sch/auto_name.md) | Selects the land-management decision table evaluated for an HRU's schedule. |
| [Condition variable](../../../../introduction-1/decision-tables/lum.dtl/var.md), [limit variable](../../../../introduction-1/decision-tables/lum.dtl/lim_var.md), [operator](../../../../introduction-1/decision-tables/lum.dtl/lim_op.md), [limit constant](../../../../introduction-1/decision-tables/lum.dtl/lim_const.md), [alternative](../../../../introduction-1/decision-tables/lum.dtl/alt.md) | Choose the state, construct the comparison threshold and specify the comparison. |
| [Action type](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [action name](../../../../introduction-1/decision-tables/lum.dtl/name.md), [constant](../../../../introduction-1/decision-tables/lum.dtl/const.md), [second constant](../../../../introduction-1/decision-tables/lum.dtl/const2.md), [file pointer](../../../../introduction-1/decision-tables/lum.dtl/fp.md) | Choose the irrigation action and supply its depth and control values. The action name `ponding` selects ponding logic. |
| [Irrigation operation](../../../../introduction-1/management-practices/irr.ops/name_irr.md), [depth](../../../../introduction-1/management-practices/irr.ops/irr_amt.md), [efficiency](../../../../introduction-1/management-practices/irr.ops/irr_eff.md), [runoff fraction](../../../../introduction-1/management-practices/irr.ops/surq_rto.md) | Supplies the method, efficiency and runoff fraction. The unlimited `irr_demand` application takes its depth directly from the operation. |
| [Irrigation HRU table](../../../../introduction-1/water-allocation/water_hru_irr.wal/dtbl_lum_j.md), [place-of-use maximum rate](../../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md) | Select the per-HRU table for allocation delivery and set the place-of-use rate limit. |

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Mean growing-plant water-stress factor | Direct | Averages only growing plants. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L70-L85) |
| Stress factor of one with no growing plants | Code-only safeguard | Supplies a value when the average would have a zero denominator. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L79-L85) |
| Soil deficit threshold | Modified | Expressed through a field-capacity reference, subtraction and a less-than comparison. Other operators and references are available. [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L283-L310) |
| Ponding threshold and target depth | Direct | `irr_demand` produces zero at or above the trigger. The separate `irr_wallo` and `irrigate` ponding action branches compute a top-up when the table activates them. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L131-L141) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L249-L255) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L272-L278) |
| Depth-to-volume conversion | Direct | Converts prescribed or ponding demand using HRU area. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L137-L145) |
| Net application and runoff | Modified | Net applied depth uses efficiency and runoff fraction. Runoff scaling and the depth source depend on the action. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L145-L151) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L249-L259) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L272-L282) |
| Availability and rate checks | Code-only safeguard | A direct withdrawal requires storage to exceed demand. Allocation uses strict comparisons and has the rate-limit reset gap described above. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L285-L338) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L50-L64) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L88-L95) |
| Legacy automatic-irrigation operation and fixed parameter set | Not implemented | The management schedule invokes user-defined alternatives and actions. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190) |

### Changes from SWAT 2009

SWAT 2009 used a dedicated automatic-irrigation operation with a stress or deficit trigger and a maximum per-application depth. SWAT+ expresses the trigger and application through land-management decision tables and named irrigation operations. When water is allocated through a place of use, the application also depends on available supply and the delivery checks.

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), section 6:2.1.2 and Table 6:2-1, describes the legacy trigger and application settings in prose. This subsection has no numbered equations. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, p. 376](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=403).
- **Tier D (SWAT+ module paper).** Arnold et al. (2018), section 3.1.1 and Table 5, illustrates a plant water-stress threshold of 0.8 and an application of 25 mm. The paper describes the decision-table approach. The implementation above follows the pinned revision. [Use of Decision Tables to Simulate Management in SWAT+](https://doi.org/10.3390/w10060713).
- **Tier E (Code-only safeguard).** The no-growing-plant fallback, strict availability comparisons and allocation cutoff of $10^{-6}$ m³ come from the implementation cited above.
