# Ponds, Wetlands, and Paddies

Ponds, depressional wetlands, and bunded rice paddies hold surface water within a hydrologic response unit (HRU). A pond or wetland can spread as it fills. A paddy is represented as a flat field, so an increase in volume raises the mean ponding depth over the field. A weir holds water up to its crest and can release water above the crest.

The daily surface-water balance carries any remaining water forward to the next day.

$$
V = V_{\text{stored}} + V_{\text{in}} + V_{\text{pcp}} - V_{\text{out}} - V_{\text{evap}} - V_{\text{seep}} \qquad \text{8:1.2.1}
$$

where

- $V$ is the water stored at the end of the day ($\text{m}^3$).
- $V_{\text{stored}}$ is the water stored at the beginning of the day ($\text{m}^3$).
- $V_{\text{in}}$ is the inflow over the day ($\text{m}^3$), which can include surface run-on, routed tile water, overbank flow, applied irrigation, or groundwater inflow when those pathways contribute.
- $V_{\text{pcp}}$ is the volume added by direct precipitation over the day ($\text{m}^3$).
- $V_{\text{out}}$ is the surface discharge from the impoundment over the day ($\text{m}^3$).
- $V_{\text{evap}}$ is the volume evaporated from standing water over the day ($\text{m}^3$).
- $V_{\text{seep}}$ is the net volume transferred from standing water into the soil over the day ($\text{m}^3$), after crediting any saturation excess returned to storage.

Canopy cover reduces evaporative demand at the water surface. Evaporation draws on water already standing in the HRU before the day's direct rainfall and applied irrigation enter storage. Seepage follows those additions. A permeable bed allows water to enter the soil, but limited room in the profile can reduce the net loss from the impoundment. The outlet then acts on the water that remains after seepage.

For a flat paddy, the mean ponding depth follows from dividing stored volume by the field area.

$$
d = \frac{V_{\text{pond}}}{10^4 A_{\text{field}}} \qquad \text{8:1.2.2}
$$

where $d$ is mean ponding depth ($\text{m}$), $V_{\text{pond}}$ is the volume at the time of evaluation ($\text{m}^3$), and $A_{\text{field}}$ is the HRU area ($\text{ha}$). The factor $10^4$ converts hectares to square metres. The same volume produces shallower ponding on a larger field, so field area affects whether the water reaches the crest.

- [Surface Area](surface-area.md) describes the storage-dependent wetted area and the flat-paddy assumption.
- [Inflow](inflow.md) describes the connections that deliver run-on, tile water, irrigation, and overbank flow.
- [Precipitation](precipitation.md) explains the conversion of rainfall depth over the HRU to storage volume.
- [Evaporation](evaporation.md) describes canopy shading and the limit set by available standing water.
- [Seepage](seepage.md) describes infiltration, the soil storage limit, and groundwater exchange.
- [Outflow](outflow/README.md) describes decision-table releases and paddy weir discharge.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.1 Daily wetland water balance | $V = V_{\text{stored}} + V_{\text{in}} + V_{\text{pcp}} - V_{\text{out}} - V_{\text{evap}} - V_{\text{seep}}$ | **Sequential HRU/channel steps** (`et_act` runs before `wetland_control`; run-on has unit mismatch; dry-day fluxes can skip zeroing) |
| 8:1.2.2 Flat paddy mean ponding depth | $d = V_{\text{pond}} / (10^4 A_{\text{field}})$ | **Exact match in `wetland_control`** (`dep = wet(j)%flo / wsa1 / 1000.` where `wsa1 = 10 * area_ha`) |

**Initialization and area.** [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L37-L82) matches the HRU's `surf_stor` name to a wetland record and copies the named hydrology row into `wet_hyd(iihru)`. [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L156) initializes principal and emergency volumes from depth times full HRU area, subject to the weir override when a weir index is already set; `psa` scales only initial wetted area ([`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L203-L217)), whereas daily routing uses the bounded quadratic fraction for non-paddies and full HRU area for paddies ([`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L97)).

**Inflow and evaporation.** [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L269-L307) adds incoming surface run-on (and tile run-on when surface run-on exceeds `1.e-6` mm) in depth units (`mm` from [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L263-L272)) directly to `wet(j)` without converting to $\text{m}^3$ ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L278)). Connected overbank flow enters separately during channel routing ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205)). [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L205) then subtracts open-water evaporation using `ihyd` (a hydrology database row index rather than HRU index) into `wet_hyd` ([`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L85)), before [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L69-L81) sets initial depth and adds rain and applied irrigation (where continuous `wet_irrp` relies on daily-reset `irrig%eff`: [`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L90-L110), [`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L535)).

**Seepage and release.** [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L99-L139) evaluates conductivity seepage or calls [`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_wetland.f90#L126-L151), checks soil acceptance, and later [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L71-L92) may return excess soil water. After seepage, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L177) computes release ponding depth over `wsa1 = hru(j)%area_ha * 10.` before calling either `res_weir_release` (`hyd == 'paddy'`) or `conditions` / `res_hydro` (`res_rel.dtl`):

```fortran
      !! compute depth and set weir_hgt
      if (hru(j)%area_ha > 1.e-6) then
        dep = wet(j)%flo / wsa1 / 1000.    !m = m3 / (ha*10) / 1000.
      else
        dep = 0.
      end if
      weir_hgt = wet_ob(j)%weir_hgt   !m
      wet_ob(j)%depth = dep           !m
      pvol_m3 = wet_ob(j)%pvol
      evol_m3 = wet_ob(j)%evol
```

For paddies, [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L37-L79) and [`res_weir_release.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_weir_release.f90#L100-L129) drain volume above `evol` and integrate weir discharge; for non-paddies, [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L103-L110) and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L184-L193) compute `ht2%flo` and floor remaining `wet(j)%flo` at zero without capping `ht2%flo` to storage.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| End-of-day storage $V$ | `wet(j)%flo` | Remaining ponded water after daily fluxes ($\text{m}^3$) |
| Start-of-day storage $V_{\text{stored}}$ | `wet(j)%flo` at step entry | Carried over from previous day ($\text{m}^3$) |
| Inflow $V_{\text{in}}$ | `ht1`, `irrig%applied`, `wet_inflow`, channel overbank | HRU run-on (`hru_control`), irrigation, `gwflow_wetland`, `sd_channel_sediment3` ($\text{m}^3$) |
| Precipitation $V_{\text{pcp}}$ | `wet_wat_d(j)%precip` | `w%precip * wsa1` in `wetland_control` ($\text{m}^3$) |
| Outflow $V_{\text{out}}$ | `ht2%flo` (`surfq(j)` in mm) | `res_weir_release` (`paddy`) or `res_hydro` (`res_rel.dtl`; $\text{m}^3$) |
| Evaporation $V_{\text{evap}}$ | `wet_wat_d(j)%evap` | Computed earlier in `et_act` ($\text{m}^3$) |
| Seepage $V_{\text{seep}}$ | `wet_wat_d(j)%seep` | `wetland_control` conductivity or `gwflow_wetland` minus soil rejection ($\text{m}^3$) |
| Mean ponding depth $d$ | `dep` (`wet_ob(j)%depth`) | `wet(j)%flo / wsa1 / 1000.` where `wsa1 = 10 * area_ha` (m) |
| Standing volume at evaluation $V_{\text{pond}}$ | `wet(j)%flo` | Active ponded water before outlet routing ($\text{m}^3$) |
| Field area $A_{\text{field}}$ | `hru(j)%area_ha` | [hru-data.hru](../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) (ha) |
| Wetland setup & hydrology | [`wetland.wet`](../../../../introduction-1/wetlands/wetland.wet/README.md), [`hydrology.wet`](../../../../introduction-1/wetlands/hydrology.wet/README.md) | `wet_read` (trailing `WEIR` unread), `wet_read_hyd` (`psa`, `esa`, `k` fallbacks), `wet_initial` |
| Outflow rules & weir controls | [`res_rel.dtl`](../../../../introduction-1/decision-tables/res_rel.dtl/README.md), [`weir.res`](../../../../introduction-1/reservoirs/weir.res/README.md), [`management.sch`](../../../../introduction-1/landuse-and-management/management.sch/README.md) | Non-paddy decision-table releases (`res_hydro`) and paddy weir geometry/schedule (`mgt_sched`) |

### Changes from SWAT 2009

SWAT 2009 used a fraction of subbasin drainage to supply ponds and wetlands, and a power law to give their wetted area. It used a seasonal target for ponds and fixed storage-threshold rules for wetlands. In SWAT+, named HRU storage receives routed inflows, uses a storage-dependent wetland area or full field area for paddies, and couples seepage to the HRU soil profile. Non-paddy outflow uses configurable release rules. Paddy management can adjust the weir crest and schedule irrigation to maintain ponding.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 8:1.2 gives the original pond and wetland balance and routing rules. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=550)
- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. The evaporation routine credits this study for its treatment of canopy shading over ponded water. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
