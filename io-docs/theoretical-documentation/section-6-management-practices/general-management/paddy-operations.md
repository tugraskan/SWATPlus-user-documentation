# Paddy Irrigation, Puddling and Weirs

A bunded rice paddy stores water over the field surface. Puddling works the upper soil while it is wet and can reduce seepage from the ponded layer. A weir sets the elevation at which the field can begin draining. Irrigation replenishes ponded water when its depth falls below the management threshold. The [ponds and wetlands chapter](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md) explains the rest of the water balance and outlet routing.

#### Puddling and wet tillage

The puddling operation can assign a positive replacement value for the effective saturated hydraulic conductivity of the upper layer. The value controls the initial daily seepage estimate before adjustment for water already in the soil profile. With the standard soil seepage calculation, the estimate is limited by the ponded volume.

$$
V_{\text{seep,pot}}=\min(V_{\text{pond}},\,10 A_{\text{wet}}K_{\text{puddle}}\Delta t)
$$

where:

- $V_{\text{seep,pot}}$ is the potential daily seepage volume (m³).
- $V_{\text{pond}}$ is ponded volume available for seepage (m³).
- $A_{\text{wet}}$ is wetted area (ha), equal to field area for a paddy.
- $K_{\text{puddle}}$ is the current effective upper-layer conductivity (mm/h).
- $\Delta t$ is the daily time step (24 h). The factor 10 converts mm over ha to m³.

Puddling also sets the mass of sediment suspended in the ponded water from a specified concentration.

$$
M_{\text{sed}}=10^{-6} C_{\text{sed}}V_{\text{pond}}
$$

where $M_{\text{sed}}$ is the replacement suspended-sediment mass (t), $C_{\text{sed}}$ is the specified concentration (ppm, treated as mg/L), and $V_{\text{pond}}$ is water volume at the time of puddling (m³).

With ponding deeper than 1 mm, wet tillage takes a fraction of the material in each worked soil layer into a mixed pool. The unworked part of a partly intersected layer contributes no mass.

$$
f_i=e_{\text{mix}}\frac{L_{\text{worked},i}}{L_i}, \qquad M_{\text{mix}}=\sum_i f_i M_i
$$

where:

- $i$ indexes the soil layers.
- $f_i$ is the dimensionless fraction mixed from layer $i$.
- $e_{\text{mix}}$ is the dimensionless mixing efficiency of the implement.
- $L_{\text{worked},i}$ and $L_i$ are the intersected and total thicknesses of layer $i$ (mm).
- $M_i$ and $M_{\text{mix}}$ are the initial soil stock in layer $i$ and the combined mixed stock for the constituent (kg/ha).

For constituents shared with the ponded water, the fraction assigned to that water is its depth divided by the combined water and tillage depth. Redistribution to the soil uses layer-specific depth weights. Soil-only constituents are redistributed using soil depth weights.

$$
M_{\text{pond,new}}=A\,M_{\text{mix}}\frac{h}{D+h}
$$

where $M_{\text{pond,new}}$ is the resulting constituent mass in the ponded water (kg), $A$ is field area (ha), $M_{\text{mix}}$ is the mixed stock for that constituent (kg/ha), and $h$ and $D$ are ponding and tillage depths (mm). This is a depth-weighted representation. See the implementation notes for the affected nutrient stocks and shallow-depth handling.

#### Weir and spillway settings

Raising the weir increases the volume that can be held below its crest. A scheduled crest adjustment and a decision-table crest adjustment impose different minimum emergency storage volumes.

$$
V_{\text{principal}}=10 A H_{\text{crest}}, \qquad
V_{\text{emergency,new}}=\max(V_{\text{emergency,old}},\,\alpha V_{\text{principal}})
$$

where:

- $V_{\text{principal}}$ is storage at the weir crest (m³).
- $A$ is the field area (ha).
- $H_{\text{crest}}$ is the crest height above the bottom (mm).
- $V_{\text{emergency,new}}$ and $V_{\text{emergency,old}}$ are the emergency storage thresholds (m³).
- $\alpha$ is the dimensionless minimum emergency-to-principal ratio, 1.1 for a scheduled adjustment and 1.2 for the wetland decision-table adjustment.

The paddy outlet can release water above the crest. When discharge is active, storage above the emergency threshold spills first, then the weir drains the remaining water above the crest over hourly increments.

#### Continuous irrigation

Under a continuous irrigation schedule, the refill check starts when stored ponding depth falls below 90% of the target. Precipitation for the day reduces the requested refill, with a lower bound of zero.

$$
V_{\text{request}}=10 A \max(0,\,H_{\text{target}}-h-P)
$$

where $V_{\text{request}}$ is requested irrigation volume (m³), $A$ is field area (ha), and $H_{\text{target}}$, $h$ and $P$ are the target depth, stored ponding depth and daily precipitation (mm).

Application efficiency and runoff fraction determine how much of the withdrawn water is available for ponding.

$$
I_{\text{applied}}=\frac{V_{\text{withdrawn}}}{10A}\eta(1-f_{\text{runoff}}), \qquad
I_{\text{runoff}}=\frac{V_{\text{withdrawn}}}{10A}\eta f_{\text{runoff}}
$$

where:

- $I_{\text{applied}}$ and $I_{\text{runoff}}$ are the calculated application and runoff depths (mm).
- $V_{\text{withdrawn}}$ is the withdrawal (m³).
- $A$ is field area (ha).
- $\eta$ is the dimensionless application efficiency.
- $f_{\text{runoff}}$ is the dimensionless fraction assigned to runoff.

The applied depth is converted back to volume over the field and added to surface storage.

### Source Code Implementation

#### Inputs

| Input | How SWAT+ uses it |
| --- | --- |
| [Schedule operation](../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [data 1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [data 2](../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [data 3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) | `pudl` uses data 1 for the tillage record and data 2 for the puddling record. `weir` uses data 1 for the weir record and data 3 for crest height (mm). `irrp` uses data 1 for the irrigation record and data 2 for the water-source type. Positive data 3 sets the target depth and is also copied to the source ID. Zero stops refill. A negative value takes the target from the irrigation record and enables refill if that target is positive. [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L27-L33) [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L561) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L589-L617) |
| [Puddling conductivity](../../../introduction-1/landuse-and-management/puddle.ops/wet_hc.md), [sediment concentration](../../../introduction-1/landuse-and-management/puddle.ops/sed.md) | Positive `wet_hc` replaces the current wetland seepage parameter. `sed` replaces ponded sediment mass after conversion from ppm. The reader loads the nutrient concentration fields, but both puddling branches use only the conductivity and sediment settings from this record. [mgt_read_puddle.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_puddle.f90#L41-L44) [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L17-L27) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L589-L610) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L959-L985) |
| [Tillage depth](../../../introduction-1/databases/tillage.til/mix_dp.md), [mixing efficiency](../../../introduction-1/databases/tillage.til/mix_eff.md) | Supply `deptil` and `effmix`. With 1 mm or less of ponding, the operation uses the soil-only mixer selected by the soil-carbon option. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L66-L74) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L609-L617) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L984-L992) |
| [Decision-table action](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [name](../../../introduction-1/decision-tables/lum.dtl/name.md), [option](../../../introduction-1/decision-tables/lum.dtl/option.md), [first constant](../../../introduction-1/decision-tables/lum.dtl/const.md), [second constant](../../../introduction-1/decision-tables/lum.dtl/const2.md) | `puddle` takes its tillage record from the action name and puddling record from the option. `weir_height` with option `wet` uses the first constant for crest height (mm). Irrigation actions named `ponding` take the target from the first constant and store the threshold from the second. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L141) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L278) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L938-L993) |
| [Wetland hydrology record](../../../introduction-1/wetlands/wetland.wet/hyd.md), [baseline conductivity](../../../introduction-1/wetlands/hydrology.wet/k.md), [principal depth](../../../introduction-1/wetlands/hydrology.wet/dp_ps.md), [emergency depth](../../../introduction-1/wetlands/hydrology.wet/dp_es.md) | Wetland initialization resolves the named hydrology row and sets conductivity and initial spillway storage. The hydrology name `paddy` selects the flat-field outlet path. [wet_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L62-L68) [wet_read_hyd.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L63) [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L84) [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L149) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L193) |
| [Weir record](../../../introduction-1/reservoirs/weir.res/README.md) | Supplies discharge coefficient, exponent and width to the selected outlet. Initialization uses the record height when a weir entry is available. The scheduled adjustment can change the weir index and sets the crest from the schedule. [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L137-L149) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L108) |
| [Irrigation amount](../../../introduction-1/management-practices/irr.ops/irr_amt.md), [efficiency](../../../introduction-1/management-practices/irr.ops/irr_eff.md), [runoff fraction](../../../introduction-1/management-practices/irr.ops/surq_rto.md) | `irrp` loads efficiency and runoff fraction when scheduled. The amount supplies the target depth when schedule data 3 is negative. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L548) |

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

Three suspected wet-mixing bugs are visible in 43ce5456. The routine loads existing pond-water nutrients into `smix` and then clears it before mixing soil, so the final assignments can overwrite existing nutrient mass. For the partly tilled layer, the pond-water redistribution weight uses combined water and tillage depth in its numerator, thereby including the ponding depth again. A first layer thicker than the working depth also sends the routine to a branch that references layer zero. The depth substitution from below 10 mm to 11 mm occurs after the combined depth is calculated. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L74-L106) [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L190)

The `paddy` outlet calls the dedicated weir routine. It checks for head above the crest and a positive weir index, spills water above the emergency threshold and limits hourly release to water above the crest. Other wetlands go through the release decision table, which has a separate weir calculation. The dedicated outlet assumes a valid weir row when the index is positive. An empty weir database combined with the default index of 1 is an already-tracked suspected bug. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L193) [res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L205-L221) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L37-L51) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L67-L79) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L127) [reservoir_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L53-L55)

#### Refill routing

The HRU checks the continuous-irrigation flag and depth threshold after management and before wetland routing. For a resolved channel or reservoir, refill draws up to 99% of storage, with no withdrawal at or below 0.001 m³. If the recognized source branch has no usable object, the routine can assign the requested volume directly, as it does for an unlimited source. The withdrawal and application are separate steps. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L309-L339) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L58) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L105)

The application calculation is shown below. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110)

```fortran
      !irrig(j)%eff = irrop_db(mgt%op1)%eff
      !irrig(j)%frac_surq = irrop_db(mgt%op1)%surq
      irrig(j)%applied = irrig(j)%water%flo / wsa1 * irrig(j)%eff * (1. - irrig(j)%frac_surq) !mm
      irrig(j)%runoff = irrig(j)%water%flo / wsa1 * irrig(j)%eff * irrig(j)%frac_surq !mm
```

Two suspected refill bugs affect 43ce5456. The daily reset clears efficiency and the refill routine does not reload it. On a later refill day, a finite source can therefore lose water while application and irrigation runoff both calculate as zero. The aquifer branch also uses stored depth in mm as though it were a volume in m³ when calculating the withdrawal. In the separate decision-table irrigation path, the aquifer storage is explicitly converted to volume. [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L536) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L88-L110) [aquifer_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aquifer_module.f90#L37-L41) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L285-L291)

The decision-table `irr_demand` action named `ponding` uses its own threshold and accounts for irrigation already applied when updating depth. The `irr_wallo` and `irrigate` ponding branches calculate the target deficit without subtracting daily rain and use the selected record's efficiency directly. The scheduled `irpm` dispatcher has a fixed-amount paddy application, but the schedule reader resolves the irrigation record for `irrm` and `irrp` only, leaving the `irpm` record index at its default zero. This is a suspected schedule lookup bug in 43ce5456. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L141) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L278) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580) [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L164-L170)

#### Equation-to-code status

| SWAT+ formulation or rule | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Puddling conductivity and potential seepage | SWAT+ addition | A positive puddling value replaces wetland conductivity. The standard path estimates seepage and adjusts it for profile storage. With GWFlow enabled, the conductivity is converted to m/day for groundwater exchange. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L597-L600) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L971-L974) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L139) [gwflow_wetland.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L60-L72) |
| Suspended sediment mass | SWAT+ addition | Scheduled and decision-table puddling both set ponded sediment mass from concentration and stored volume. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L597-L600) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L971-L974) |
| Mixed soil fraction, pooled stock and pond allocation | Modified | Wet tillage extends soil mixing to selected pond-water constituents. The pinned implementation has the stock and depth problems described above. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L90-L124) [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L190) |
| Shallow tillage depth and wet/dry dispatch | Code-only safeguard | A positive tillage depth below 10 mm is replaced with 11 mm within the wet mixer. The management paths fall back to soil-only mixing at ponded depths of 1 mm or less. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L74-L93) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L609-L617) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L984-L992) |
| Crest height and emergency storage floor | SWAT+ addition | The scheduled operation floors emergency storage at 110% of principal storage. The decision-table wetland action floors it at 120%. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L938-L949) |
| Paddy outlet and emergency release | SWAT+ addition | The dedicated outlet spills excess emergency storage first, then applies a capped hourly weir release. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L190) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L67-L79) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L127) |
| Refill threshold and demand | SWAT+ addition | Continuous refill triggers below 90% of target and requests only the positive deficit after rainfall. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L537-L555) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L332) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) |
| Withdrawal cap and source fallback | Code-only safeguard | The finite channel and reservoir branches cap withdrawal at 99% of volume and use an availability threshold. Unresolved sources can use the full request. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L30-L58) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L105) |
| Applied and runoff depths, addition to ponded storage | SWAT+ addition | The refill routine partitions withdrawal using application efficiency and runoff fraction. Wetland routing adds the applied depth as volume. The daily efficiency reset can suppress delivery. [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L81) [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) |
| Other paddy irrigation entry points | SWAT+ addition | Decision-table ponding actions have their own depth and demand rules. The fixed-amount scheduled branch has the record lookup defect described above. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L125-L141) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L242-L278) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580) [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) |

### Changes from SWAT 2009

SWAT 2009 documents conventional tillage, manual and automatic irrigation, and impoundment or release of pothole storage. SWAT+ adds a named puddling operation, wet tillage coupled to ponded constituents, adjustable weir crests and depth-based paddy refills. The legacy pothole chapter describes overflow, scheduled release and tile flow. The dedicated paddy outlet calculates drawdown above a weir crest.

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, sections 6:1.6, 6:2 and 8:1.3, documents legacy tillage, water management and pothole routing. [References](../../references.md) · [TR-406, pothole outflow, p. 529](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=558)
- **Tier A (Primary checked).** Choi, Jeong and Kim (2017), section 2, describes puddling, controlled ponding and weir release in APEX-Paddy. It provides background for the physical processes. [References](../../references.md) · [Water 9, 869](https://doi.org/10.3390/w9110869)
- **Tier D (SWAT+ module paper).** Arnold et al. (2018), section 2.1, documents decision-table management in SWAT+. The operation-specific constants and rules above follow the pinned implementation. [Water 10, 713](https://doi.org/10.3390/w10060713)
- **Tier E (Code-only safeguard).** The small-depth tillage substitution and finite-source withdrawal cap are implementation rules. [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L90-L93) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L83)
