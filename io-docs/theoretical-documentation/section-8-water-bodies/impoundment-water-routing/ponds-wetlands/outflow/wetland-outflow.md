# Wetland and Paddy Outflow

A bunded rice field can retain a shallow layer of water for crop growth. Water above its outlet crest drains through the weir. Raising the crest retains more water for a given field area. Lowering it increases the head and can drain the field more quickly. In ponds and wetlands governed by release rules, discharge can instead respond to a storage target, an operating schedule, or a prescribed flow.

#### Paddy weir and emergency spill

The paddy is treated as flat with a fixed water surface equal to the area of its hydrologic response unit. Ponded depth is the stored volume divided by that area, expressed in square metres. Head is the part of that depth above the outlet crest.

$$
h=\max\!\left(0,\frac{V}{10000A}-z_{\text{c}}\right)
$$

where $h$ is head above the crest ($\text{m}$), $V$ is ponded storage ($\text{m}^3$), $A$ is the positive paddy area ($\text{ha}$), and $z_{\text{c}}$ is crest height above the field bed ($\text{m}$). The factor of 10000 converts hectares to square metres.

If the weir is active and there is positive head at the start of release, any storage above emergency capacity spills first.

$$
V_{\text{spill}}=\max(0,V_{\text{start}}-V_{\text{em}})
$$

where $V_{\text{spill}}$ is emergency spill volume ($\text{m}^3$), $V_{\text{start}}$ is storage at the start of release ($\text{m}^3$), and $V_{\text{em}}$ is emergency storage ($\text{m}^3$).

After emergency spill, the remaining storage determines the head for the first hourly calculation. For a positive head exponent, runoff over a wider crest or under a larger head gives a higher instantaneous flow. The area multiplier is empirical and uses the numerical field area in hectares.

$$
q= (0.45 A) C_d W h^k
$$

where

- $q$ is instantaneous weir discharge ($\text{m}^3\,\text{s}^{-1}$).
- $A$ is the paddy area entered numerically in hectares so that $0.45 A$ is a dimensionless multiplier.
- $C_d$ is the discharge coefficient with effective units $\text{m}^{2-k}\,\text{s}^{-1}$.
- $W$ is the crest width ($\text{m}$).
- $h$ is head above the crest ($\text{m}$).
- $k$ is the dimensionless head exponent.

An hourly release is limited to the volume above the crest. The storage and head fall after each hourly deduction, so the next hour begins with a lower discharge when water was released. The daily outlet volume is the emergency spill plus the sum of up to 24 hourly releases.

$$
V_{\text{hour}}=\min\!\left(3600q,\ 10000Ah\right)
$$

where $V_{\text{hour}}$ is the hourly release ($\text{m}^3$), $q$ is discharge at the start of the hour ($\text{m}^3\,\text{s}^{-1}$), $A$ is the paddy area ($\text{ha}$), and $h$ is head at the start of the hour ($\text{m}$). The factor of 3600 converts discharge to an hourly volume.

#### Rule-based release

For a pond or wetland governed by release rules, an operating condition can select one or more discharge actions. A drawdown action can release a share of the volume above a reference storage. An emergency action can release all storage above a higher threshold. A fixed-discharge action instead requests a daily volume based on the specified rate.

When the release rules select no action below normal storage, they reproduce the historical no-release case.

$
V_{\text{out}}=0
\quad \text{for } V<V_{\text{nor}}
\qquad \text{8:1.2.14}
$

where $V_{\text{out}}$ is the daily release ($\text{m}^3$), $V$ is current storage ($\text{m}^3$), and $V_{\text{nor}}$ is normal storage ($\text{m}^3$).

A single drawdown action can reproduce the historical ten-day drawdown when its reference is normal storage and the action applies only between normal and maximum storage.

$$
V_{\text{out}}=\frac{V-V_{\text{nor}}}{10}
\quad \text{for } V_{\text{nor}}\le V\le V_{\text{mx}}
\qquad \text{8:1.2.15}
$$

where $V_{\text{out}}$ is the daily release ($\text{m}^3$), $V$ is current storage ($\text{m}^3$), $V_{\text{nor}}$ is normal storage ($\text{m}^3$), and $V_{\text{mx}}$ is maximum storage ($\text{m}^3$). The divisor is the number of days in the drawdown period.

If the emergency action is selected on its own above maximum storage, with the emergency threshold set to that maximum, it reproduces the historical spill.

$$
V_{\text{out}}=V-V_{\text{mx}}
\quad \text{for } V>V_{\text{mx}}
\qquad \text{8:1.2.16}
$$

where $V_{\text{out}}$ is the daily release ($\text{m}^3$), $V$ is current storage ($\text{m}^3$), and $V_{\text{mx}}$ is maximum storage ($\text{m}^3$).

### Source Code Implementation

#### Paddy release and crest setting

After adding precipitation and applied irrigation and accounting for seepage, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L81) and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L130-L182) pass storage-derived depth, `wet_ob(j)%weir_hgt`, and `wet_ob(j)%evol` to `res_weir_release` when `wet_dat_c(ires)%hyd == "paddy"`. Paddy area stays equal to HRU area. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L83-L105)

[`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L34-L79) fixes `nstep = 1` independently of `time%step`. The routine requires positive initial head and `wet_ob(jres)%iweir > 0` before either emergency spill or hourly drainage. It deducts emergency excess before calculating the hourly release. The active loop recomputes head after each hourly deduction and stops early when remaining above-crest volume is at most 0.001 m³ or the updated head is at most 0.0001 m. It accumulates the release in `ht2%flo` and writes the final volume back to `wbody%flo`. The `nstep > 1` branch is unreachable at this revision. [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L79-L129)

The wetland object starts with `iweir = 1`. At initialization, when a weir row is available, its height overrides the principal depth for crest setting and principal storage, and emergency storage is raised to at least 1.2 times principal storage. This initialization applies to non-paddy wetlands too. Without a weir row, initialization uses principal depth for the crest. The paddy discharge loop still indexes row 1 if head is positive and the row is absent, which can access outside the allocated array. [`reservoir_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L52-L62), [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L149), [`res_read_weir.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_weir.f90#L23-L55), [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L67-L79), [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L108)

A scheduled `weir` operation sets the crest from `op3` in millimetres, recomputes principal storage, and raises emergency storage if needed to 1.1 times the new principal storage. The name in `op_char` selects the rating row when it matches a record. An unmatched name leaves the previous row selected even though the crest is updated. The land-management decision-table action `weir_height` with option `wet` can also reset the crest and principal storage, with a 1.2 emergency-storage floor. The `WEIR` column shown in the example `wetland.wet` is outside the record the reader consumes. [`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L25-L33), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523), [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L939-L949), [`wet_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L62-L68), [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L5-L14)

The weir routine tests `wet_hyd(ihyd)%name` for its area calculation. Here `ihyd` is the hydrology database row, while `wet_hyd` is indexed by HRU. A hydrology row beyond the HRU array bounds can therefore cause an out-of-bounds read. For an in-range lookup, both area branches use the full HRU area on this paddy call because the controller already set `wbody_wb%area_ha` to that area. [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L85), [`hru_allo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_allo.f90#L35-L53), [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L67), [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L92-L98), [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L37-L49)

#### Non-paddy release and available storage

[`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L93) resolves the wetland’s release table by name. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L196) evaluates `conditions` once and calls `res_hydro` with principal and emergency storage. With one applicable `days` action, `file_pointer = pvol`, `const2 = 1`, and `const = 10`, the full-day calculation reproduces equation 8:1.2.15 when the principal volume is the normal volume. With only `ab_emer` active above the maximum and one pass per day, it reproduces equation 8:1.2.16 when the emergency volume is that maximum. If no actions apply, release stays at its initial zero, reproducing equation 8:1.2.14 when no actions are selected below normal storage. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L62), [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L135)

When `time%step` exceeds one, `res_hydro` reapplies selected actions on every pass. `days` divides its contribution by the number of passes. Fixed `rate` and `ab_emer` do not divide their contributions, and storage is unchanged between those passes. The non-paddy controller floors remaining storage at zero without capping returned `ht2%flo` to available water. A fixed release larger than storage or a repeated emergency release can therefore report more water than was available. The decision-table `weir` action also follows its own subdaily handling. See the [reservoir release formulations](../../reservoirs/outflow/average-annual-release-rate-for-uncontrolled-reservoir.md) for the shared action equations and step behavior. [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L137), [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L190-L224), [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L345-L353), [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L184-L196)

| Input | How SWAT+ uses it |
| --- | --- |
| [`hyd`](../../../../../introduction-1/wetlands/wetland.wet/hyd.md) | The hydrology record name `paddy` selects the paddy weir routine. Other names select release through the decision table. |
| [`rel`](../../../../../introduction-1/wetlands/wetland.wet/rel.md) | Names the `res_rel.dtl` table used for non-paddy release. |
| [`weir`](../../../../../introduction-1/wetlands/wetland.wet/weir.md) | Trailing example column. The wetland reader discards it, so it cannot assign a weir. |
| [`disch_co`](../../../../../introduction-1/reservoirs/weir.res/disch_co.md) | Rating coefficient used in weir discharge. |
| [`weir_wd`](../../../../../introduction-1/reservoirs/weir.res/weir_wd.md) | Crest width from the selected rating row (m). |
| [`vel_co`](../../../../../introduction-1/reservoirs/weir.res/vel_co.md) | Height field in `weir.res` (m). It sets the initial crest and principal storage when a weir row is available. Selecting a row during a scheduled operation uses the scheduled height. |
| [`energy_co`](../../../../../introduction-1/reservoirs/weir.res/energy_co.md) | Head exponent from the selected rating row. |
| [`op_data1`](../../../../../introduction-1/landuse-and-management/management.sch/op_data1.md) | For a scheduled `weir` operation, supplies `op_char`, the name used to select the rating row. |
| [`op_data3`](../../../../../introduction-1/landuse-and-management/management.sch/op_data3.md) | For a scheduled `weir` operation, supplies the replacement crest height (mm). |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Selects the non-paddy release action, such as `days`, `rate`, `ab_emer`, or `weir`. |
| [`file_pointer`](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) | For `days`, selects the storage reference. For `weir`, selects the rating row. The crest height comes from the wetland object. |
| [`dp_ps`](../../../../../introduction-1/wetlands/hydrology.wet/dp_ps.md) | Principal depth (mm) sets initial principal storage when the weir record does not override it. |
| [`dp_es`](../../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) | Emergency depth (mm) sets the initial emergency volume. Initialization or a crest adjustment can raise that volume. |

### Changes from SWAT 2009

The historical wetland rule specified no release below normal storage, a ten-day drawdown between normal and maximum storage, and emergency spill above maximum storage. SWAT+ can reproduce those cases with matching release conditions and actions. Paddy discharge instead follows a head-dependent weir rating with a crest that can change during the season. [SWAT 2009 theoretical documentation, pp. 524–525](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)

### Related literature

- [Sakaguchi et al. (2014)](https://doi.org/10.1016/j.agwat.2014.01.009) developed and evaluated a paddy-water-balance module for SWAT.
- The U.S. Bureau of Reclamation derives a rectangular broad-crested weir relation and explains how the head and discharge coefficient affect flow. The area multiplier and adjustable head exponent above are SWAT+ implementation choices. [Water Measurement Manual, chapter 2, section 13](https://www.usbr.gov/tsc/techreferences/mands/wmm/chap02_13.html)
