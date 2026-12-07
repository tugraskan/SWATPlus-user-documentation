# Wetland and Paddy Outflow

Surface discharge from HRU-embedded impoundments follows two distinct physical formulations depending on whether the system is operated as a bunded paddy with a physical spillway weir or as a depressional pond/wetland governed by storage-based release rules.

For bunded rice paddies, discharge occurs whenever standing water depth $h$ exceeds the active weir crest height $h_{\text{weir}}$ ($\text{m}$), giving head above crest $h_{\text{above}} = \max(0, \; h - h_{\text{weir}})$:

$$q_{\text{weir}} = 0.45 \, A_{\text{hru}} \, C_d \, W_{\text{weir}} \, h_{\text{above}}^{k_{\text{weir}}}$$

where:
- $q_{\text{weir}}$ is instantaneous weir discharge rate ($\text{m}^3/\text{s}$)
- $A_{\text{hru}}$ is HRU area ($\text{ha}$)
- $C_d$ is weir discharge coefficient
- $W_{\text{weir}}$ is weir crest width ($\text{m}$)
- $h_{\text{above}}$ is water head above the weir crest ($\text{m}$)
- $k_{\text{weir}}$ is dimensionless weir head exponent

Daily weir outflow is integrated over sub-daily steps (capped at storage above crest and emergency volume), and any standing water exceeding emergency ponding depth overflows instantaneously.

For natural ponds and depressional wetlands, outflow is controlled by storage thresholds relative to principal and emergency capacities ($V_{\text{pr}}$, $V_{\text{em}}$) via daily drawdown rates, fractional release rates, or emergency-spill rules.

### Source Code Implementation

Outflow branching in [`wetland_control.f90#L179-L197`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L197) tests `wet_dat_c(ires)%hyd == "paddy"`:
- **Paddy weir branch:** Calls [`res_weir_release.f90#L45-L120`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L45-L120), which loops `24` hourly substeps when `nstep == 1` (`ic = 1, 24`) and applies the scaled weir equation `wbody_wb%area_ha * 0.45 * res_weir(iweir)%c * res_weir(iweir)%w * hgt_above ** res_weir(iweir)%k` ([`res_weir_release.f90#L84-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L84-L108)). Note that `wet_ob%iweir` defaults to `1` and can be raised or lowered during scheduled paddy operations in [`mgt_sched.f90#L510-L564`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L510-L564), whereas the trailing `WEIR` token in shipped `wetland.wet` files is unread.
- **Decision-table branch:** Non-paddy wetlands call `conditions` and [`res_hydro.f90#L103-L353`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L103-L353) using `dtbl_res(irel)`, then update `wet(j)%flo = max(0., wet(j)%flo - ht2%flo)`.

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
      
      !! surface runoff from wetland is discharge (outflow) ht2
      surfq(j) = ht2%flo / wsa1 !mm
        
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`hyd`](../../../../../introduction-1/wetlands/wetland.wet/hyd.md) | Selects `'paddy'` weir discharge (`res_weir_release`) vs. decision-table release |
| [`rel`](../../../../../introduction-1/wetlands/wetland.wet/rel.md) | Points non-paddy wetlands to their `res_rel.dtl` decision table |
| [`weir`](../../../../../introduction-1/wetlands/wetland.wet/weir.md) | Unread example token in `wetland.wet`; active weir record comes from `wet_ob%iweir` |
| [`disch_co`](../../../../../introduction-1/reservoirs/weir.res/disch_co.md) | Weir discharge coefficient $C_d$ in `res_weir_release` |
| [`weir_wd`](../../../../../introduction-1/reservoirs/weir.res/weir_wd.md) | Weir crest width $W_{\text{weir}}$ ($\text{m}$) |
| [`vel_co`](../../../../../introduction-1/reservoirs/weir.res/vel_co.md) | Weir crest height above bed $h_{\text{weir}}$ ($\text{m}$); also sets paddy `pvol` at init |
| [`energy_co`](../../../../../introduction-1/reservoirs/weir.res/energy_co.md) | Weir head exponent $k_{\text{weir}}$ |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Release rule option (`days`, `rate`, `dyrt`, `weir`, etc.) for non-paddy wetlands |
| [`dp_ps`](../../../../../introduction-1/wetlands/hydrology.wet/dp_ps.md) | Sets `pvol` threshold for decision-table wetland release rules |
| [`dp_es`](../../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) | Sets emergency storage ceiling `evol` for overflow calculations |
