# Impounded/Depressional Areas

A hydrologic response unit (HRU) can hold surface water in a wetland or managed paddy above its soil profile. Precipitation, irrigation and runoff from connected areas can replenish the ponded water. Evaporation removes water to the atmosphere, seepage supplies the underlying soil, and controlled release carries water downstream.

$$
V_{\mathrm{end}} = V_{\mathrm{start}} + V_{\mathrm{in}} + 10A(P+I) - V_{\mathrm{evap}} - V_{\mathrm{seep}} - V_{\mathrm{out}}
$$

where:

- $V_{\mathrm{end}}$ and $V_{\mathrm{start}}$ are end-of-day and start-of-day ponded storage (m³).
- $V_{\mathrm{in}}$ is routed inflow entering the impoundment during the day (m³).
- $A$ is HRU area (ha).
- $P$ and $I$ are precipitation and net irrigation depths added to the impoundment during the day (mm). The factor of 10 converts depth over a hectare to cubic metres.
- $V_{\mathrm{evap}}$ is evaporation from standing water over the day (m³).
- $V_{\mathrm{seep}}$ is net seepage from the impoundment during the day (m³), positive for loss from the impoundment.
- $V_{\mathrm{out}}$ is managed or overflow discharge over the day (m³).

A flat paddy uses the HRU area for ponding depth and seepage. An ordinary wetland can have a wetted area that changes with storage. Its effective ponding depth for release calculations is still expressed over the HRU area.

$$
d = \frac{V}{10A}
$$

where $d$ is effective ponding depth (mm), $V$ is current ponded volume (m³), and $A$ is HRU area (ha).

With the standard seepage calculation, potential seepage is limited by available ponded water. Soil saturation and percolation can further reduce the flux. A groundwater model can instead calculate the wetland exchange.

$$
V_{\mathrm{seep,pot}} = \min\!\left(V_{\mathrm{pond}},\,10K_{\mathrm{bed}}\Delta t A_{\mathrm{wet}}\right)
$$

where $V_{\mathrm{seep,pot}}$ is potential seepage (m³), $V_{\mathrm{pond}}$ is ponded water available before seepage (m³), $K_{\mathrm{bed}}$ is the effective wetland hydraulic conductivity (mm/h), $\Delta t$ is the daily time step (24 h), and $A_{\mathrm{wet}}$ is the wetted area used for seepage (ha).

In a managed paddy, the weir crest controls the depth above which water can discharge. The head above the crest is:

$$
h = \max(0,\,d/1000-z_{\mathrm{crest}})
$$

where $h$ is head above the crest (m), $d$ is effective ponding depth (mm), and $z_{\mathrm{crest}}$ is the weir crest height above the paddy surface (m). Non-paddy wetlands can use release rules based on stored water and other conditions. See [Ponds and wetlands in Section 8](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md).

### Source Code Implementation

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

A scheduled `irrp` operation enables a separate ponding top-up. If depth falls below its minimum, the requested depth is the positive shortfall to the target after subtracting today's precipitation. Two suspected bugs at `43ce5456` affect this path. The daily reset zeros the efficiency that `irrp` sets when scheduled, so continued withdrawal can produce zero applied irrigation on later days. The aquifer branch also compares a demand in cubic metres with aquifer storage in millimetres without converting by aquifer area. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L555) [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L236-L239) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L331) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L88-L110) [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L112-L121)

Routed surface and tile inflow enter the HRU in depth units and are added directly to volumetric ponded storage. This is a suspected unit-conversion bug at `43ce5456`. The reported balance can therefore differ from the physical volume balance above. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L263-L272) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L278)

There are additional source-level balance concerns at `43ce5456`. The non-paddy release floors storage at zero without lowering the discharge returned to the HRU when a release exceeds storage. The upward soil check can retain excess after a layer has absorbed it, reducing reported seepage. Both are tracked in the model issue register. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L123-L139) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L185-L196)

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [HRU surface storage](../../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md) | Selects the wetland definition associated with the HRU. |
| [Wetland hydrology](../../../introduction-1/wetlands/wetland.wet/hyd.md), [wetland release](../../../introduction-1/wetlands/wetland.wet/rel.md) | Select the hydrology record and release table. The hydrology name `paddy` selects the paddy branch. |
| [Wetland hydraulic conductivity](../../../introduction-1/wetlands/hydrology.wet/k.md), [wetland geometry](../../../introduction-1/wetlands/hydrology.wet/README.md), [puddled-soil conductivity](../../../introduction-1/landuse-and-management/puddle.ops/wet_hc.md) | Supply seepage and storage-area parameters for the standard wetland calculation. |
| [Weir definition](../../../introduction-1/reservoirs/weir.res/README.md), [management schedule](../../../introduction-1/landuse-and-management/management.sch/README.md) | Supply discharge parameters and schedule management of the crest and continuous irrigation. |

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Daily ponded-water balance | Modified | Run-on, evaporation, precipitation, irrigation, seepage and release are handled in sequence across the HRU and wetland routines. Run-on units and the release floor can cause departures from this balance as described above. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L270-L279) [et_act.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L183-L198) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L69-L81) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L133-L139) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L196) |
| Effective ponding depth | Direct | The code stores depth in metres, so it divides the displayed expression by 1000. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L175) |
| Potential seepage | Modified | The formula initializes standard seepage. Groundwater exchange and soil-profile constraints can change the flux. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L96-L106) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L108-L139) |
| Wetland area bounds and storage floor | Code-only safeguard | Non-paddy wetted fraction is limited to 0.01 to 1.0. Non-paddy storage is floored at zero after release. [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L83-L97) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L185-L196) |
| Head above paddy crest | Direct | The release routine uses head in metres and recomputes it as storage falls. [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L43-L51) [res_weir_release.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L123) |
| Scheduled paddy top-up | Modified | The trigger checks ponding depth. The demand subtracts rainfall, and the effectiveness of continued applications is subject to the daily efficiency reset described above. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L331) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110) [time_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L236-L239) |
| Standalone pothole object | Not implemented | The active impoundment uses HRU wetland storage. A legacy pothole count remains declared. [maximum_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/maximum_data_module.f90#L14-L16) [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L67) |

### Changes from SWAT 2009

The formulation still represents a water body over an HRU soil profile. In SWAT+, impoundment and release operate through the HRU wetland definition, with a paddy branch for managed ponding. Paddy scheduling can adjust the weir crest and enable depth-triggered top-up. Ordinary wetland release can be governed by a decision table.

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), section 6:2.3, identifies the ponded HRU representation and refers readers to Chapter 8:1. Section 6:2.3 has no numbered equations. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, p. 377](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=404).
- **Tier E (Code-only safeguard).** The area bounds, zero floor and numerical thresholds above are implementation details of the pinned source.
