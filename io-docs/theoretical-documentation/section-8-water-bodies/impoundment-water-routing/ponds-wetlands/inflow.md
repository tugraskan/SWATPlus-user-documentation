# Inflow

Water can enter ponded storage as runoff from connected land, direct precipitation, applied irrigation, or floodwater from a linked reach. Tile drainage can accompany surface run-on. Where groundwater exchange is enabled, groundwater can also enter the storage. These pathways act at different points in the simulation. The input from a channel is evaluated during channel routing, while rain and irrigation are credited in the receiving wetland's daily balance.

For a daily water budget, the major additions can be expressed on a common volume basis.

$$
V_{\text{in}} =
V_{\text{runon}} + V_{\text{rain}} + V_{\text{irr}} +
V_{\text{ob}} + V_{\text{gw}}
$$

where

- $V_{\text{in}}$ is the total of these additions during the day ($\text{m}^3$).
- $V_{\text{runon}}$ is the volume of received surface run-on and any tile water routed with it ($\text{m}^3$).
- $V_{\text{rain}}$ is direct [precipitation](precipitation.md) over the receiving HRU ($\text{m}^3$).
- $V_{\text{irr}}$ is irrigation applied to ponded storage after accounting for application efficiency and irrigation runoff ($\text{m}^3$).
- $V_{\text{ob}}$ is the overbank volume delivered from linked channels ($\text{m}^3$).
- $V_{\text{gw}}$ is groundwater inflow to connected wetland storage, when enabled ($\text{m}^3$).

This budget describes the physical pathways. The implementation below details a unit mismatch in the routed run-on addition. Water returned from saturated soil is a separate adjustment to the soil and ponded water balance.

A managed paddy can request irrigation to make up the depth shortfall after allowing for the day's precipitation. It checks whether ponding is below a trigger before evaluating this request.

$$
V_{\text{demand}} = 10 A_{\text{H}}\max(0,D_{\text{target}}-D_{\text{stored}}-R)
$$

where

- $V_{\text{demand}}$ is the requested withdrawal ($\text{m}^3$).
- $A_{\text{H}}$ is the full HRU area ($\text{ha}$).
- $D_{\text{target}}$ is the target ponding depth ($\text{mm}$).
- $D_{\text{stored}}$ is the carried ponding depth at the irrigation check ($\text{mm}$).
- $R$ is the day's precipitation depth ($\text{mm}$).
- $10$ converts millimetres over hectares to cubic metres.

For a linked reach, the wetland's emergency storage defines the upper target for overbank filling. The transfer also depends on the remaining overbank water, so several wetlands linked to the same reach draw from a shared volume in sequence.

### Source Code Implementation

#### Land run-on and overbank flow

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L263-L272) converts incoming surface and tile hydrographs to per-area units before HRU processing. With an active impoundment and `hin_sur%flo > 1.e-6` mm, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L269-L300) forms `ht1 = hin_sur + tile_fr_surf * hin_til`, with `tile_fr_surf = 1.` at that point, and adds it directly to `wet(j)`. The hydrograph addition sums components directly, mixing depths and per-hectare loads with storage in cubic metres and total masses. [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1337-L1355) Tile run-on alone does not trigger this addition. Incoming lateral and aquifer flows are routed through soil separately. Wetland output accumulates the same `ht1` after the print warm-up period. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L270-L274)

[`overbank_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/overbank_read.f90#L57-L66) reads the channel links and [`sd_channel_surf_link.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L27-L66) expands linked objects to the receiving HRU list. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L106-L138) estimates the overbank fraction from peak flow relative to adjusted bankfull flow. When the fraction exceeds 0.05, it assigns that fraction of the channel hydrograph's volume to the overbank budget. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205) computes `wet_fill = evol - wet%flo` for each linked HRU and limits a positive request by the remaining budget. When a receiving HRU has active storage and the transferred fraction of channel flow exceeds `1.e-6`, it adds the proportional hydrograph to `wet` and `wet_in_d` and removes it from the channel hydrograph. The routine adjusts the shared budget before checking for active storage or positive room. A linked HRU with positive capacity remaining but inactive storage can consume the budget without a transfer. For example, the `impound_off` action clears wetland storage but leaves emergency capacity in place. A wetland already above emergency capacity can increase the budget for later links. [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L909-L918)

#### Irrigation and other additions

Scheduled `irpm` computes `irrig(j)%applied` directly from the input depth, efficiency and runoff fraction. Decision-table irrigation can also set the applied depth. [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L577), [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L241-L282)

For continuous paddy irrigation, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L342) calls `wet_irrp` when ponding is below its management threshold, before calling the wetland balance for active storage. [`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L24-L28) computes the demand shown above. [`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L110) can withdraw from a channel, reservoir or aquifer before using `irrig(j)%eff` to calculate the applied depth. [`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) resets efficiency to zero daily, and `wet_irrp` leaves its own efficiency assignment commented out. A scheduled `irrp` operation can reload efficiency on the day it runs. On later days without that assignment, the continuous routine can deduct water from its source but credit zero applied depth, even while continuous irrigation remains enabled. [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L559)

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L74-L105) adds rain, applied irrigation and irrigation nitrate using the full HRU area to convert depths to volume. When groundwater exchange is enabled, [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L136-L146) adds groundwater inflow to storage and the inflow record. Later, [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L81-L92) can return excess soil water to ponded storage or route it to outflow when the weir is below 1 mm.

| Input | How SWAT+ uses it |
| --- | --- |
| [`init`](../../../../introduction-1/wetlands/wetland.wet/init.md) | Selects the initialization record used to find the organic-mineral water set. [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L47-L55), [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L151-L157) |
| [`vol`](../../../../introduction-1/initialization/om_water.ini/vol.md) | Fraction of principal capacity used for initial storage. It sets the opening balance. [`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1285-L1293) |
| [`chan_surf.lin`](../../../../introduction-1/connectivity/chan_surf.lin.md) | Defines channel links to floodplain objects from which the receiving HRU list is built. |
| [`hru_frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) | Parsed as `frac`. It does not scale routed run-on, rain or irrigation additions. |

### Changes from SWAT 2009

Equation 8:1.2.8 used a contributing fraction and the non-inundated subbasin area to estimate the inflow from surface runoff, lateral flow and groundwater. SWAT+ uses explicit routing connections for land and channel inflows. Routine lateral and aquifer inputs go through the soil, and the optional groundwater exchange follows its own connection to wetland storage. Applied irrigation enters the HRU water balance separately from routed inflow.

### Related literature

Sakaguchi et al. (2014) developed and evaluated a paddy module for SWAT that represents ponding within hydrologic response units and adjusts irrigation to avoid overflow. [Development and evaluation of a paddy module for improving hydrological simulation in SWAT](https://doi.org/10.1016/j.agwat.2014.01.009)
