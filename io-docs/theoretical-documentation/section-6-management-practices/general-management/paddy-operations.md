# Paddy Irrigation, Puddling and Weirs

A bunded rice paddy stores water over the field surface. Puddling works the upper soil while it is wet and can reduce seepage from the ponded layer. A weir sets the elevation at which the field can begin draining. Irrigation replenishes ponded water when its depth falls below the management threshold. The [ponds and wetlands chapter](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md) explains the rest of the water balance and outlet routing.

### Puddling and wet tillage

The puddling operation can assign a positive replacement value for the effective saturated hydraulic conductivity of the upper layer. This value then controls the daily [seepage](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/seepage.md) from the ponded water.

Puddling also sets the mass of sediment suspended in the ponded water from a specified concentration.

$$
M_{\text{sed}}=10^{-6} C_{\text{sed}}V_{\text{pond}} \qquad \text{6:1.12.1}
$$

where:

- $M_{\text{sed}}$ is the replacement suspended-sediment mass (metric tons).
- $C_{\text{sed}}$ is the specified concentration (ppm, treated as mg/L).
- $V_{\text{pond}}$ is water volume at the time of puddling (m³).

With ponding deeper than 1 mm, wet tillage takes a fraction of the material in each worked soil layer into a mixed pool, as in [mechanical tillage](tillage/README.md).

For constituents shared with the ponded water, the fraction assigned to that water is its depth divided by the combined water and tillage depth. Redistribution to the soil uses layer-specific depth weights. Soil-only constituents are redistributed using soil depth weights.

$$
M_{\text{pond,new}}=A\,M_{\text{mix}}\frac{h}{D+h} \qquad \text{6:1.12.2}
$$

where:

- $M_{\text{pond,new}}$ is the resulting constituent mass in the ponded water (kg).
- $A$ is the field area (ha).
- $M_{\text{mix}}$ is the mixed stock for that constituent (kg/ha).
- $h$ is the ponding depth (mm).
- $D$ is the tillage depth (mm).

This is a depth-weighted representation.

### Weir and spillway settings

Raising the weir increases the volume that can be held below its crest (see [Surface Area and Volume](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/surface-area.md)). A scheduled crest adjustment and a decision-table crest adjustment impose different minimum emergency storage volumes.

$$
V_{\text{emergency,new}}=\max(V_{\text{emergency,old}},\,\alpha V_{\text{principal}}) \qquad \text{6:1.12.3}
$$

where:

- $V_{\text{emergency,new}}$ is the emergency storage volume after the adjustment ($\text{m}^3$).
- $V_{\text{emergency,old}}$ is the emergency storage volume before the adjustment ($\text{m}^3$).
- $\alpha$ is the dimensionless minimum emergency-to-principal ratio, 1.1 for a scheduled adjustment and 1.2 for the wetland decision-table adjustment.
- $V_{\text{principal}}$ is storage at the weir crest (m³).

The paddy outlet can release water above the crest. When discharge is active, storage above the emergency threshold spills first, then the weir drains the remaining water above the crest over hourly increments.

### Continuous irrigation

Under a continuous irrigation schedule, the refill check starts when stored ponding depth falls below 90% of the target. The request is the depth still needed after rainfall, as described in [Inflow to Wetlands and Paddies](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/inflow.md).

Application efficiency and runoff fraction determine how much of the withdrawn water is available for ponding.

$$
I_{\text{applied}}=\frac{V_{\text{withdrawn}}}{10A}\eta(1-f_{\text{runoff}}), \quad
I_{\text{runoff}}=\frac{V_{\text{withdrawn}}}{10A}\eta f_{\text{runoff}} \qquad \text{6:1.12.4}
$$

where:

- $I_{\text{applied}}$ is the depth applied to the pond (mm).
- $V_{\text{withdrawn}}$ is the withdrawal (m³).
- $A$ is the field area (ha).
- $\eta$ is the dimensionless application efficiency.
- $f_{\text{runoff}}$ is the dimensionless fraction assigned to runoff.
- $I_{\text{runoff}}$ is the depth lost as runoff (mm).

The applied depth is converted back to volume over the field and added to surface storage.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:1.12.1 Suspended sediment mass | $M_{\text{sed}}=10^{-6} C_{\text{sed}}V_{\text{pond}}$ | **SWAT+ addition**. Scheduled and decision-table puddling both set ponded sediment mass from concentration and stored volume. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L597-L600) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L971-L974) |
| 6:1.12.2 Pond share of the mixed pool | $M_{\text{pond,new}}=A\,M_{\text{mix}}\frac{h}{D+h}$ | **Modified**. Wet tillage extends soil mixing to selected pond-water constituents. The pinned implementation has the stock and depth problems described above. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L90-L124) [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L190) |
| 6:1.12.3 Emergency storage after a crest change | $V_{\text{emergency,new}}=\max(V_{\text{emergency,old}},\,\alpha V_{\text{principal}})$ | **SWAT+ addition**. The scheduled operation floors emergency storage at 110% of principal storage. The decision-table wetland action floors it at 120%. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L938-L949) |
| 6:1.12.4 Applied and runoff depths | $I_{\text{applied}}=\frac{V_{\text{withdrawn}}}{10A}\eta(1-f_{\text{runoff}}), \quad I_{\text{runoff}}=\frac{V_{\text{withdrawn}}}{10A}\eta f_{\text{runoff}}$ | **SWAT+ addition**. The refill routine partitions withdrawal using application efficiency and runoff fraction. Wetland routing adds the applied depth as volume. The daily efficiency reset can suppress delivery. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81) [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) |
| Puddling conductivity and potential seepage | Not an equation | **SWAT+ addition**. A positive puddling value replaces wetland conductivity. The standard path estimates seepage and adjusts it for profile storage. With GWFlow enabled, the conductivity is converted to m/day for groundwater exchange. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L597-L600) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L971-L974) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L139) [gwflow_wetland.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L60-L72) |
| Shallow tillage depth and wet/dry dispatch | Not an equation | **Code-only safeguard**. A positive tillage depth below 10 mm is replaced with 11 mm within the wet mixer. The management paths fall back to soil-only mixing at ponded depths of 1 mm or less. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L74-L93) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L609-L617) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L984-L992) |
| Paddy outlet and emergency release | Not an equation | **SWAT+ addition**. The dedicated outlet spills excess emergency storage first, then applies a capped hourly weir release. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L190) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L67-L79) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L127) |
| Refill threshold and demand | Not an equation | **SWAT+ addition**. Continuous refill triggers below 90% of target and requests only the positive deficit after rainfall. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L537-L555) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L332) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) |
| Withdrawal cap and source fallback | Not an equation | **Code-only safeguard**. The finite channel and reservoir branches cap withdrawal at 99% of volume and use an availability threshold. Unresolved sources can use the full request. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L30-L58) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L105) |
| Other paddy irrigation entry points | Not an equation | **SWAT+ addition**. Decision-table ponding actions have their own depth and demand rules. The fixed-amount scheduled branch has the record lookup defect described above. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L141) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L278) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580) [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) |

#### Inputs

- Scheduled paddy operations: `pudl`, `weir`, `irrp` (`op_typ`, `op_data1`–`op_data3`). Input: [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [op_data2](../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) via [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L27-L33), [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L561), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L589-L617)
- Puddling conductivity and sediment: `wet_hc`, `sed`. Input: [wet_hc](../../../introduction-1/landuse-and-management/puddle.ops/wet_hc.md), [sed](../../../introduction-1/landuse-and-management/puddle.ops/sed.md) via [mgt_read_puddle.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_puddle.f90#L41-L44), [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L17-L27), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L589-L610), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L959-L985)
- Tillage depth and mixing efficiency: `deptil`, `effmix` (dry fallback if depth $\le 1$ mm). Input: [mix_dp](../../../introduction-1/databases/tillage.til/mix_dp.md), [mix_eff](../../../introduction-1/databases/tillage.til/mix_eff.md) via [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L66-L74), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L609-L617), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L984-L992)
- Decision-table paddy actions: `act_typ`, `name`, `option`, `const`, `const2`. Input: [act_typ](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [name](../../../introduction-1/decision-tables/lum.dtl/name.md), [option](../../../introduction-1/decision-tables/lum.dtl/option.md), [const](../../../introduction-1/decision-tables/lum.dtl/const.md), [const2](../../../introduction-1/decision-tables/lum.dtl/const2.md) via [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L141), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L278), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L938-L993)
- Wetland hydrology and depths: `hyd` (`paddy` selects outlet), `k`, `dp_ps`, `dp_es`. Input: [hyd](../../../introduction-1/wetlands/wetland.wet/hyd.md), [k](../../../introduction-1/wetlands/hydrology.wet/k.md), [dp_ps](../../../introduction-1/wetlands/hydrology.wet/dp_ps.md), [dp_es](../../../introduction-1/wetlands/hydrology.wet/dp_es.md) via [wet_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L62-L68), [wet_read_hyd.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L63), [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L84), [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L149), [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L193)
- Weir outlet coefficients and crest: `weir.res` parameters. Input: [weir.res](../../../introduction-1/reservoirs/weir.res/README.md) via [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L137-L149), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523), [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L108)
- Irrigation depth, efficiency, and runoff: `irr_amt`, `irr_eff`, `surq_rto`. Input: [irr_amt](../../../introduction-1/management-practices/irr.ops/irr_amt.md), [irr_eff](../../../introduction-1/management-practices/irr.ops/irr_eff.md), [surq_rto](../../../introduction-1/management-practices/irr.ops/surq_rto.md) via [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L548)

#### Wet mixing and outlet control

The mixed fraction is calculated from the part of each layer inside the tillage depth. For redistribution into water, nitrate, ammonium, organic N and sediment-bound P are taken from the corresponding mixed soil stocks. The ponded soluble-P assignment draws on the mixed active soil P stock. The following excerpt is from [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L174).

```fortran
        ! update nutreint amount in the ponding water
        wet(jj)%no3  = smix(1) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha !kg
        wet(jj)%nh3  = smix(3) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%solp = smix(7) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%orgn = smix(8) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%sedp = smix(9) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
```

Three suspected wet-mixing bugs are visible in the current SWAT+ source. The routine loads existing pond-water nutrients into `smix` and then clears it before mixing soil, so the final assignments can overwrite existing nutrient mass. For the partly tilled layer, the pond-water redistribution weight uses combined water and tillage depth in its numerator, thereby including the ponding depth again. A first layer thicker than the working depth also sends the routine to a branch that references layer zero. The depth substitution from below 10 mm to 11 mm occurs after the combined depth is calculated. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L74-L106) [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L190)

The `paddy` outlet calls the dedicated weir routine. It checks for head above the crest and a positive weir index, spills water above the emergency threshold and limits hourly release to water above the crest. Other wetlands go through the release decision table, which has a separate weir calculation. The dedicated outlet assumes a valid weir row when the index is positive. An empty weir database combined with the default index of 1 is an already-tracked suspected bug. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L193) [res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L205-L221) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L37-L51) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L67-L79) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L127) [reservoir_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L53-L55)

#### Refill routing

The HRU checks the continuous-irrigation flag and depth threshold after management and before wetland routing. For a resolved channel or reservoir, refill draws up to 99% of storage, with no withdrawal at or below 0.001 m³. If the recognized source branch has no usable object, the routine can assign the requested volume directly, as it does for an unlimited source. The withdrawal and application are separate steps. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L309-L339) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L58) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L105)

The request itself is computed in [`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28):

```fortran
      j = ihru
      wsa1 = hru(j)%area_ha * 10.

      !! store initial values
      irrig(j)%demand = max(0., hru(j)%irr_hmax - wet_ob(j)%depth*1000. - w%precip) * wsa1 !m3
```

The application calculation is shown below. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110)

```fortran
      !irrig(j)%eff = irrop_db(mgt%op1)%eff
      !irrig(j)%frac_surq = irrop_db(mgt%op1)%surq
      irrig(j)%applied = irrig(j)%water%flo / wsa1 * irrig(j)%eff * (1. - irrig(j)%frac_surq) !mm
      irrig(j)%runoff = irrig(j)%water%flo / wsa1 * irrig(j)%eff * irrig(j)%frac_surq !mm
```

Two suspected refill bugs affect the current SWAT+ source. The daily reset clears efficiency and the refill routine does not reload it. On a later refill day, a finite source can therefore lose water while application and irrigation runoff both calculate as zero. The aquifer branch also uses stored depth in mm as though it were a volume in m³ when calculating the withdrawal. In the separate decision-table irrigation path, the aquifer storage is explicitly converted to volume. [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L536) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L88-L110) [aquifer_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aquifer_module.f90#L37-L41) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L285-L291)

The decision-table `irr_demand` action named `ponding` uses its own threshold and accounts for irrigation already applied when updating depth. The `irr_wallo` and `irrigate` ponding branches calculate the target deficit without subtracting daily rain and use the selected record's efficiency directly. The scheduled `irpm` dispatcher has a fixed-amount paddy application, but the schedule reader resolves the irrigation record for `irrm` and `irrp` only, leaving the `irpm` record index at its default zero. This is a suspected schedule lookup bug in the current SWAT+ source. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L141) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L278) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580) [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L164-L170)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{\text{sed}}$ (ppm) | `puddle(ipud)%sed` | [sed](../../../introduction-1/landuse-and-management/puddle.ops/sed.md) in `puddle.ops` |
| $M_{\text{sed}}$ (metric tons) | `wet(j)%sed` | Replaced by the puddling operation |
| $V_{\text{pond}}$ ($\text{m}^3$) | `wet(j)%flo` | Ponded volume |
| $M_{\text{pond,new}}$ (kg) | `wet(j)%no3`, `%nh3`, `%orgn`, `%solp`, `%sedp` | Assigned in `mgt_newtillmix_wet` |
| $M_{\text{mix}}$ (kg/ha) | `smix` | Pooled soil stocks, indexed by constituent |
| $h$, $D$ (mm) | `wet_ob(jj)%depth * 1000.`, `dtil` | Their sum is `tdep` |
| $V_{\text{principal}}$, $V_{\text{emergency,old}}$, $V_{\text{emergency,new}}$ ($\text{m}^3$) | `wet_ob(j)%pvol`, `wet_ob(j)%evol` | Updated by the crest operations |
| $\alpha$ | `1.1` or `1.2` | Constants in `mgt_sched` and `actions` |
| $V_{\text{withdrawn}}$ ($\text{m}^3$) | `irrig(j)%water%flo` | Withdrawn in `wet_irrp` |
| $I_{\text{applied}}$, $I_{\text{runoff}}$ (mm) | `irrig(j)%applied`, `irrig(j)%runoff` | Set in `wet_irrp` |
| $\eta$, $f_{\text{runoff}}$ | `irrig(j)%eff`, `irrig(j)%frac_surq` | [irr\_eff](../../../introduction-1/management-practices/irr.ops/irr_eff.md) and [surq\_rto](../../../introduction-1/management-practices/irr.ops/surq_rto.md) in `irr.ops` |
| $A$ (ha) | `hru(j)%area_ha` | HRU area |

### Changes from SWAT 2009

SWAT 2009 documents conventional tillage, manual and automatic irrigation, and impoundment or release of pothole storage. SWAT+ adds a named puddling operation, wet tillage coupled to ponded constituents, adjustable weir crests and depth-based paddy refills. The legacy pothole chapter describes overflow, scheduled release and tile flow. The dedicated paddy outlet calculates drawdown above a weir crest.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.6, §6:2, and §8:1.3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Arnold, J.G., K. Bieger, M.J. White, R. Srinivasan, J.D. Dunbar, and P.M. Allen. 2018. Use of decision tables to simulate management in SWAT+. _Water_ 10(6):713. [doi:10.3390/w10060713](https://doi.org/10.3390/w10060713).
- Choi, S.K., J. Jeong, and M.K. Kim. 2017. Simulating the effects of agricultural management on water quality dynamics in rice paddies for sustainable rice production: Model development and validation. _Water_ 9(11):869. [DOI](https://doi.org/10.3390/w9110869).
