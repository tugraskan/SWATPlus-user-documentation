# Inflow

Water can enter ponded storage as runoff from connected land, direct precipitation, applied irrigation, or floodwater from a linked reach. Tile drainage can accompany surface run-on. Where groundwater exchange is enabled, groundwater can also enter the storage. These pathways act at different points in the simulation. The input from a channel is evaluated during channel routing, while rain and irrigation are credited in the receiving wetland's daily balance.

The daily additions to ponded storage come from these sources:

- surface run-on received from connected land, with any tile water routed with it;
- direct [precipitation](precipitation.md) over the receiving HRU;
- irrigation applied to ponded storage, after application efficiency and irrigation runoff;
- overbank water delivered from linked channels;
- groundwater inflow to connected wetland storage, when enabled.

Water returned from saturated soil is a separate adjustment to the soil and ponded water balance.

A managed paddy can request irrigation to make up the depth shortfall after allowing for the day's precipitation. It checks whether ponding is below a trigger before evaluating this request.

$$
V_{\text{demand}} = 10 A_{\text{H}}(D_{\text{target}}-D_{\text{stored}}-R) \qquad \text{8:1.2.13}
$$

where:

- $V_{\text{demand}}$ is the requested withdrawal ($\text{m}^3$).
- $A_{\text{H}}$ is the full HRU area ($\text{ha}$).
- $D_{\text{target}}$ is the target ponding depth ($\text{mm}$).
- $D_{\text{stored}}$ is the carried ponding depth at the irrigation check ($\text{mm}$).
- $R$ is the day's precipitation depth ($\text{mm}$).
- $10$ converts millimeters over hectares to cubic meters.

The demand is never negative.

For a linked reach, the wetland's emergency storage defines the upper target for overbank filling. The transfer also depends on the remaining overbank water, so several wetlands linked to the same reach draw from a shared volume in sequence.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Paddy irrigation demand | 8:1.2.13 | Direct in `wet_irrp`; see known implementation issues below |

#### Land run-on and overbank flow

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L263-L272) converts incoming surface and tile hydrographs to per-area units (`mm` and `kg/ha`) before HRU processing. With an active impoundment and `hin_sur%flo > 1.e-6`, `hru_control` adds `ht1 = hin_sur + tile_fr_surf * hin_til` directly to `wet(j)`:

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L283)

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

Incoming lateral and aquifer flows are routed through soil separately, and `wetland_control` adds `ht1` to the recorded daily wetland inflow (`wet_in_d`) after the warm-up period ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L270-L274)). The parsed HRU drainage fraction (`wet_hyd%frac`, [hru_frac](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md)) does not scale run-on, rain, or irrigation.

[`overbank_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/overbank_read.f90#L57-L66) reads channel-floodplain links and [`sd_channel_surf_link.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L27-L66) expands linked objects to receiving HRUs. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L106-L138) computes the overbank fraction above `0.05` relative to bankfull flow, and [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205) computes `wet_fill = evol - wet%flo` sequentially across linked HRUs, adding the transferred hydrograph to `wet` and `wet_in_d` when the receiving impoundment is active and the transferred flow exceeds `1.e-6`.

#### Irrigation and other additions

Scheduled `irpm` operations ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L577)) and decision-table irrigation actions ([`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L241-L282)) set `irrig(j)%applied` directly. For continuous paddy irrigation, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L342) calls `wet_irrp` when ponding is below target threshold; `wet_irrp` computes volumetric demand (see [Irrigation](../../../section-6-management-practices/water-management/irrigation/README.md) for full supply and source rules):

[wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L25-L28)

```fortran
      wsa1 = hru(j)%area_ha * 10.

      !! store initial values
      irrig(j)%demand = max(0., hru(j)%irr_hmax - wet_ob(j)%depth*1000. - w%precip) * wsa1 !m3
```

[`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L110) withdraws from the configured source and multiplies by `irrig(j)%eff` to obtain applied depth. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L79-L81) then adds applied irrigation water and nitrate to storage (see [Water Management](../../../section-6-management-practices/water-management/README.md)).

When groundwater exchange is active, [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L136-L146) adds groundwater inflow to `wet(hru_id)%flo` and `wet_in_d(hru_id)%flo`; later in the HRU step, [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L81-L92) returns excess soil water to ponded storage or routes it directly to outflow when weir crest height is below `0.001` m.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Irrigation demand $V_{\text{demand}}$ | `irrig(j)%demand` | Computed in `wet_irrp` ($\text{m}^3$) |
| HRU area $A_{\text{H}}$ | `hru(j)%area_ha` | [hru-data.hru](../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) via `wsa1 = hru(j)%area_ha * 10.` (ha) |
| Target / stored / rain depths $D_{\text{target}}, D_{\text{stored}}, R$ | `hru(j)%irr_hmax`, `wet_ob(j)%depth*1000.`, `w%precip` | Paddy target depth, carried ponding depth, and daily rainfall (mm) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Run-on units do not match:** `hin_sur` and `hin_til` arrive as depth (`mm`) and per-hectare loads but are added straight to volume and total mass in `wet(j)`. Tile water with no surface run-on is skipped ([`command.f90#L263-L272`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L263-L272), [`hru_control.f90#L272-L278`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L278)) (from source reading).
* **Paddy irrigation can withdraw water but apply none:** `irrig%eff` is reset to zero every day ([`time_control.f90#L235-L239`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239)) and `wet_irrp` does not set it, so unless a scheduled `irrp` operation reloads it that day, the source loses water and the paddy receives nothing ([`wet_irrp.f90#L90-L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L90-L110)) (from source reading).
* **Some linked wetlands disturb the overbank share:** the shared overbank volume is changed before the wetland is checked, so an inactive wetland can use part of it and an overfull one can enlarge it for the others ([`sd_channel_sediment3.f90#L181-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 Eq. 8:1.2.8 used a contributing fraction and the non-inundated subbasin area to estimate inflow from surface runoff, lateral flow, and groundwater.
- SWAT+ uses explicit routing connections for land and channel inflows, routes routine lateral and aquifer inputs through the soil, allows head-driven groundwater exchange when enabled, and adds applied irrigation directly to ponded storage.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.2.3, Eq. 8:1.2.8, p. 523. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=552)
- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
