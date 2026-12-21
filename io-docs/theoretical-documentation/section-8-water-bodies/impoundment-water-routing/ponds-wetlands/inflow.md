# Inflow

Water can enter ponded storage as runoff from connected land, direct precipitation, applied irrigation, or floodwater from a linked reach. Tile drainage can accompany surface run-on. Where groundwater exchange is enabled, groundwater can also enter the storage. These pathways act at different points in the simulation. The input from a channel is evaluated during channel routing, while rain and irrigation are credited in the receiving wetland's daily balance.

For a daily water budget, the major additions can be expressed on a common volume basis.

$$
V_{\text{in}} =
V_{\text{runon}} + V_{\text{rain}} + V_{\text{irr}} +
V_{\text{ob}} + V_{\text{gw}} \qquad \text{8:1.2.12}
$$

where:

- $V_{\text{in}}$ is the total of these additions during the day ($\text{m}^3$).
- $V_{\text{runon}}$ is the volume of received surface run-on and any tile water routed with it ($\text{m}^3$).
- $V_{\text{rain}}$ is direct [precipitation](precipitation.md) over the receiving HRU ($\text{m}^3$).
- $V_{\text{irr}}$ is irrigation applied to ponded storage after accounting for application efficiency and irrigation runoff ($\text{m}^3$).
- $V_{\text{ob}}$ is the overbank volume delivered from linked channels ($\text{m}^3$).
- $V_{\text{gw}}$ is groundwater inflow to connected wetland storage, when enabled ($\text{m}^3$).

This budget describes the physical pathways. The implementation below details a unit mismatch in the routed run-on addition. Water returned from saturated soil is a separate adjustment to the soil and ponded water balance.

A managed paddy can request irrigation to make up the depth shortfall after allowing for the day's precipitation. It checks whether ponding is below a trigger before evaluating this request.

$$
V_{\text{demand}} = 10 A_{\text{H}}\max(0,D_{\text{target}}-D_{\text{stored}}-R) \qquad \text{8:1.2.13}
$$

where:

- $V_{\text{demand}}$ is the requested withdrawal ($\text{m}^3$).
- $A_{\text{H}}$ is the full HRU area ($\text{ha}$).
- $D_{\text{target}}$ is the target ponding depth ($\text{mm}$).
- $D_{\text{stored}}$ is the carried ponding depth at the irrigation check ($\text{mm}$).
- $R$ is the day's precipitation depth ($\text{mm}$).
- $10$ converts millimeters over hectares to cubic meters.

For a linked reach, the wetland's emergency storage defines the upper target for overbank filling. The transfer also depends on the remaining overbank water, so several wetlands linked to the same reach draw from a shared volume in sequence.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.12 Daily wetland inflow sum | $V_{\text{in}} = V_{\text{runon}} + V_{\text{rain}} + V_{\text{irr}} + V_{\text{ob}} + V_{\text{gw}}$ | **Conceptual sum; unit/timing caveats** (rain/irr in `wetland_control`; run-on mixes mm with $\text{m}^3$; overbank in channel loop) |
| 8:1.2.13 Paddy irrigation demand | $V_{\text{demand}} = 10 A_{\text{H}} \max(0, D_{\text{target}} - D_{\text{stored}} - R)$ | **Exact match in `wet_irrp`** (application depends on daily `irrig%eff`, reset to `0` daily unless `irrp` runs) |

#### Land run-on and overbank flow

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L263-L272) converts incoming surface and tile hydrographs to per-area units (`mm` and `kg/ha`) before HRU processing. With an active impoundment and `hin_sur%flo > 1.e-6`, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L283) adds `ht1 = hin_sur + tile_fr_surf * hin_til` directly to `wet(j)`:

```fortran
        ires =  hru(j)%dbs%surf_stor !update impoundment status Jaehak 2026
        if (ob(icmd)%hin_sur%flo > 1.e-6) then
          !!route incoming surface runoff
          if (ires > 0) then
            !! add surface runon to wetland
            ht1 = ob(icmd)%hin_sur + tile_fr_surf * ob(icmd)%hin_til
            wet(j) = wet(j) + ht1
          else
            !! route across hru - infiltrate and deposit sediment
            call rls_routesurf (icmd, tile_fr_surf)
          end if
        end if
```

Because `wet(j)` stores volume in `m^3` and total constituent masses (`t` / `kg`), this direct hydrograph addition ([`hydrograph_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L1337-L1355)) mixes per-area incoming run-on (`mm` and per-hectare loads) with ponded storage units. Tile run-on alone (`hin_sur%flo <= 1.e-6`) does not trigger this branch, incoming lateral and aquifer flows are routed through soil separately, and `wetland_control` appends `ht1` to outgoing wetland flow after the warm-up period ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L270-L274)). The parsed HRU drainage fraction (`wet_hyd%frac`, [hru_frac](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md)) does not scale run-on, rain, or irrigation.

[`overbank_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/overbank_read.f90#L57-L66) reads channel-floodplain links and [`sd_channel_surf_link.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L27-L66) expands linked objects to receiving HRUs. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L106-L138) computes the overbank fraction above `0.05` relative to bankfull flow, and [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205) computes `wet_fill = evol - wet%flo` sequentially across linked HRUs, adding the transferred hydrograph to `wet` and `wet_in_d` when the receiving impoundment is active and the transferred flow exceeds `1.e-6`. Because the shared budget is updated before checking active storage or positive room, an inactive linked HRU (such as one toggled by `impound_off` in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L909-L918)) can consume budget without transfer, while an HRU already above `evol` can enlarge the budget for downstream links.

#### Irrigation and other additions

Scheduled `irpm` operations ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L577)) and decision-table irrigation actions ([`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L241-L282)) set `irrig(j)%applied` directly. For continuous paddy irrigation, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L342) calls `wet_irrp` when ponding is below target threshold; [`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L25-L28) computes volumetric demand (see [Irrigation](../../../section-6-management-practices/water-management/irrigation/README.md) for full supply and source rules):

```fortran
      wsa1 = hru(j)%area_ha * 10.

      !! store initial values
      irrig(j)%demand = max(0., hru(j)%irr_hmax - wet_ob(j)%depth*1000. - w%precip) * wsa1 !m3
```

[`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L110) withdraws from the configured source and multiplies by `irrig(j)%eff` to obtain applied depth, while [`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) resets `irrig%eff` to zero every day and `wet_irrp` leaves its own efficiency assignment commented out. Unless a scheduled `irrp` operation ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L559)) reloads efficiency on that day, `wet_irrp` deducts water from the source while crediting zero applied depth. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) then adds applied irrigation water and nitrate to storage (see [Water Management](../../../section-6-management-practices/water-management/README.md)).

When groundwater exchange is active, [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L136-L146) adds groundwater inflow to `wet(hru_id)%flo` and `wet_in_d(hru_id)%flo`; later in the HRU step, [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L81-L92) returns excess soil water to ponded storage or routes it directly to outflow when weir crest height is below `0.001` m.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Total inflow $V_{\text{in}}$ | Sum of active inflow additions | Conceptual budget combining run-on, rain, irrigation, overbank, and groundwater |
| Land run-on $V_{\text{runon}}$ | `ht1 = ob(icmd)%hin_sur + tile_fr_surf * ob(icmd)%hin_til` | Added to `wet(j)` in `hru_control` (unit mismatch: mm added to $\text{m}^3$) |
| Direct precipitation $V_{\text{rain}}$ | `wet_wat_d(j)%precip` | Added in `wetland_control` from `w%precip * wsa1` ($\text{m}^3$) |
| Applied irrigation $V_{\text{irr}}$ | `irrig(j)%applied * wsa1` | Scheduled `irpm`/decision-table or `wet_irrp` ($\text{m}^3$) |
| Channel overbank flow $V_{\text{ob}}$ | Transferred fraction added to `wet` / `wet_in_d` | `sd_channel_sediment3` using [chan_surf.lin](../../../../introduction-1/connectivity/chan_surf.lin.md) ($\text{m}^3$) |
| Groundwater inflow $V_{\text{gw}}$ | `wet_inflow` (`wet_in_d(hru_id)%flo`) | `gwflow_wetland` when `gwflow` groundwater-wetland exchange is active ($\text{m}^3$) |
| Irrigation demand $V_{\text{demand}}$ | `irrig(j)%demand` | Computed in `wet_irrp` ($\text{m}^3$) |
| HRU area $A_{\text{H}}$ | `hru(j)%area_ha` | [hru-data.hru](../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) via `wsa1 = hru(j)%area_ha * 10.` (ha) |
| Target / stored / rain depths $D_{\text{target}}, D_{\text{stored}}, R$ | `hru(j)%irr_hmax`, `wet_ob(j)%depth*1000.`, `w%precip` | Paddy target depth, carried ponding depth, and daily rainfall (mm) |

### Changes from SWAT 2009

Equation 8:1.2.8 used a contributing fraction and the non-inundated subbasin area to estimate the inflow from surface runoff, lateral flow and groundwater. SWAT+ uses explicit routing connections for land and channel inflows. Routine lateral and aquifer inputs go through the soil, and the optional groundwater exchange follows its own connection to wetland storage. Applied irrigation enters the HRU water balance separately from routed inflow.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Texas Water Resources Institute, Technical Report No. 406, §8:1.2.3, Eq. 8:1.2.8. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
