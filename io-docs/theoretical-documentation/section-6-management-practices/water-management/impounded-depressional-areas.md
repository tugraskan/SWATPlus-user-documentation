# Impounded/Depressional Areas

A hydrologic response unit (HRU) can hold surface water in a wetland or managed paddy above its soil profile. Precipitation, irrigation and runoff from connected areas can replenish the ponded water. Evaporation removes water to the atmosphere, seepage supplies the underlying soil, and controlled release carries water downstream.

SWAT+ represents paddies, ponds, and other field-scale impoundments with the same daily storage calculation as wetlands. Section 8 gives the equations:

- [Ponds and wetlands](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md) gives the daily water balance and the ponding depth.
- [Surface area](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/surface-area.md) covers the wetted area. A flat paddy uses the whole field, while the area of an ordinary wetland changes with storage.
- [Seepage](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/seepage.md) covers the loss to the soil profile, which is limited by the ponded water and by the capacity of the soil to accept it.
- [Paddy weir and emergency spill](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/outflow/paddy-weir-and-emergency-spill.md) covers discharge above the weir crest.
- [Wetland outflow](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/outflow/wetland-outflow.md) covers release rules for other wetlands.

Management of a paddy, including puddling, crest changes, and refill, is described in [Paddy Operations](../general-management/paddy-operations.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily ponded-water balance | Not an equation | **Modified**. Run-on, evaporation, precipitation, irrigation, seepage and release are handled in sequence across the HRU and wetland routines. Run-on units and the release floor can cause departures from this balance as described below. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L270-L279) [et_act.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L183-L198) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L69-L81) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L133-L139) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L196) |
| Effective ponding depth | Not an equation | **Direct**. The code stores depth in meters, so it converts from millimeters. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L175) |
| Potential seepage | Not an equation | **Modified**. The formula initializes standard seepage. Groundwater exchange and soil-profile constraints can change the flux. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L96-L106) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L108-L139) |
| Wetland area bounds and storage floor | Not an equation | **Code-only safeguard**. Non-paddy wetted fraction is limited to 0.01 to 1.0. Non-paddy storage is floored at zero after release. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L83-L97) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L185-L196) |
| Head above paddy crest | Not an equation | **Direct**. The release routine uses head in meters and recomputes it as storage falls. [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L43-L51) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L123) |
| Scheduled paddy top-up | Not an equation | **Modified**. The trigger checks ponding depth. The demand subtracts rainfall, and the effectiveness of continued applications is subject to the daily efficiency reset described below. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L331) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110) [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L236-L239) |
| Standalone pothole object | Not an equation | **Not implemented**. The active impoundment uses HRU wetland storage. A legacy pothole count remains declared. [maximum_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/maximum_data_module.f90#L14-L16) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L67) |

#### HRU storage, seepage and release

The wetland reader loads the definitions used by the HRU's surface-storage reference. The HRU controller updates its active surface-storage index, adds eligible run-on and calls wetland processing for positive indices. Evapotranspiration runs before wetland processing and takes available soil evaporation from existing ponded storage first. The wetland routine then adds precipitation and net applied irrigation over the full HRU area. Puddling can replace the hydraulic conductivity initialized from wetland hydrology. Its standard seepage calculation uses the computed wetland area, bounded to 1 to 100% of HRU area for non-paddies, or the full HRU area for paddies. [wet_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L32-L42) [wet_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L56-L72) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L270-L279) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L321) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L347) [et_act.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L183-L198) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L69-L106) [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L134) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L596-L598) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L969-L973)

[wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L193)

```fortran
      !! wetland outflow using weir equation or decision table
      if (wet_dat_c(ires)%hyd == "paddy") then
        !! weir discharge by manual operation Jaehak 2025
        call res_weir_release (j, irel, ihyd, evol_m3, dep, weir_hgt)
        wet(j)%flo = wbody%flo
      else
        !! discharge (ht2) by decision tables
        d_tbl => dtbl_res(irel)
        wbody => wet(j)
        wbody_wb => wet_wat_d(j)
        call conditions (j, irel)
        call res_hydro (j, irel, pvol_m3, evol_m3)
        !! subtract outflow from wetland storage (similar to res_control)
        wet(j)%flo = max(0., wet(j)%flo - ht2%flo)
      end if
```

The soil-profile check can reduce standard or groundwater-computed seepage before the HRU passes it to soil-water routing. The non-paddy release uses the reservoir decision table and reports discharge as HRU runoff. For a paddy, the weir routine uses positive head above the crest and an active weir index, with an emergency spillway check and hourly discharge calculations. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L108-L139) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L344-L360) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L37-L51) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L67-L79) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L128)

A scheduled `irrp` operation enables a separate ponding top-up. If depth falls below its minimum, the requested depth is the positive shortfall to the target after subtracting today's precipitation. Two suspected bugs affect this path in the current SWAT+ source. The daily reset zeros the efficiency that `irrp` sets when scheduled, so continued withdrawal can produce zero applied irrigation on later days. The aquifer branch also compares a demand in cubic meters with aquifer storage in millimeters without converting by aquifer area. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L555) [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L236-L239) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L331) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L88-L110) [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L112-L121)

Routed surface and tile inflow enter the HRU in depth units and are added directly to volumetric ponded storage. This is a suspected unit-conversion bug in the current SWAT+ source. The reported balance can therefore differ from the physical volume balance above. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L263-L272) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L278)

There are additional source-level balance concerns. The non-paddy release floors storage at zero without lowering the discharge returned to the HRU when a release exceeds storage. The upward soil check can retain excess after a layer has absorbed it, reducing reported seepage. Both are tracked in the model issue register. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L123-L139) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L185-L196)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| HRU surface-storage index | `hru(j)%dbs%surf_stor` | Input ([surf_stor](../../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md)) |
| Wetland hydrology and release links | `wet_dat_c(ires)%hyd`, `wet_dat_c(ires)%rel` | Input ([hyd](../../../introduction-1/wetlands/wetland.wet/hyd.md), [rel](../../../introduction-1/wetlands/wetland.wet/rel.md)) |
| Seepage conductivity and wetland geometry | `wet_hyd(ihyd)%k`, geometry parameters, `puddle(ipud)%wet_hc` | Input ([k](../../../introduction-1/wetlands/hydrology.wet/k.md), [hydrology.wet](../../../introduction-1/wetlands/hydrology.wet/README.md), [wet_hc](../../../introduction-1/landuse-and-management/puddle.ops/wet_hc.md)) |
| Paddy weir and schedule operations | Weir table and scheduled crest / continuous irrigation settings | Input ([weir.res](../../../introduction-1/reservoirs/weir.res/README.md), [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md)) |

### Changes from SWAT 2009

The formulation still represents a water body over an HRU soil profile. In SWAT+, impoundment and release operate through the HRU wetland definition, with a paddy branch for managed ponding. Paddy scheduling can adjust the weir crest and enable depth-triggered top-up. Ordinary wetland release can be governed by a decision table.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2.3 and Chapter 8:1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
