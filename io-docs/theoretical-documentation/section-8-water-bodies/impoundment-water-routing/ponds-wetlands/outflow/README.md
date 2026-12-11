# Outflow

A pond or wetland temporarily stores surface water. Its outlet determines how much of that storage is retained and how much becomes runoff. In a bunded rice paddy, the outlet crest retains shallow ponding and water above the crest drains at a rate that decreases as the water level falls. In other impoundments, release rules can hold water near a preferred storage level, prescribe a discharge, or spill water above an emergency threshold.

To express a released volume as an equivalent runoff depth, spread it over the entire hydrologic response unit.

$$
R_{\text{out}}=\frac{V_{\text{out}}}{10A} \qquad \text{8:1.2.20}
$$

where $R_{\text{out}}$ is the equivalent runoff depth ($\text{mm}$), $V_{\text{out}}$ is released water volume ($\text{m}^3$), and $A$ is the area of the hydrologic response unit ($\text{ha}$). One millimetre of water spread over one hectare has a volume of $10\,\text{m}^3$.

[Wetland and Paddy Outflow](wetland-outflow.md) explains how the outlet determines the daily release and how a scheduled crest adjustment changes ponding.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.20 Equivalent runoff depth | $R_{\text{out}} = V_{\text{out}} / (10 A)$ | **Exact match in `wetland_control`** (`surfq(j) = ht2%flo / wsa1` with `wsa1 = 10 * area_ha`) |

The hydrology record name in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L62) and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L203) selects `res_weir_release` when `hyd == "paddy"`, and otherwise evaluates `conditions` and `res_hydro` using the wetland's `pvol` and `evol`, then converts `ht2%flo` into `surfq(j)` (and splits equally into `hhsurfq` when `time%step > 1`):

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
        
      if (time%step > 1) then
        do ii = 1, time%step
          !! daily total runoff
          hhsurfq(j,ii) = surfq(j) / real(time%step)
        end do
      end if
```

For positive `ht2%flo`, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L365) converts release to `wet_outflow`, records `hwb_d(j)%wet_out`, temporarily adds it to `qday` and `qdr(j)`, and clears `ht2%flo`; [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L626-L659) and [`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69) then recompute lagged `qday` from `surfq` / `hhsurfq` and overwrite `qdr(j)` ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L743-L751)). Soil routing in [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L81-L92) can also add saturation excess to `ht2%flo` and `surfq` when the weir crest is below `0.001` m after reporting in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L270-L274).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Equivalent runoff depth $R_{\text{out}}$ | `surfq(j)` (`ht2%flo / wsa1`) | Wetland outlet depth converted over full HRU area (mm) |
| Released volume $V_{\text{out}}$ | `ht2%flo` | `res_weir_release` (`paddy`) or `res_hydro` (`res_rel.dtl`; $\text{m}^3$) |
| HRU area $A$ | `hru(j)%area_ha` | [hru-data.hru](../../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) via `wsa1 = hru(j)%area_ha * 10.` (ha) |
| Hydrology type switch | `wet_dat_c(ires)%hyd` | [hyd](../../../../../introduction-1/wetlands/wetland.wet/hyd.md) selects `res_weir_release` at `paddy`, else `res_hydro` |
| Release table pointer | `wet_dat(ires)%release` | [rel](../../../../../introduction-1/wetlands/wetland.wet/rel.md) -> [res_rel.dtl](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md) |
| Weir table & pointer | `res_weir(iweir)` | [weir.res](../../../../../introduction-1/reservoirs/weir.res/README.md) (initial crest & rating); [weir](../../../../../introduction-1/wetlands/wetland.wet/weir.md) token unread by `wet_read` |

### Changes from SWAT 2009

SWAT 2009 documented separate pond and wetland rules. Pond release used a target that depended on flood season and soil water content. Wetland release was keyed to normal and maximum storage. In SWAT+, the release method depends on how the impoundment is configured. The paddy outlet responds to water depth and crest height, while the other impoundments use configurable release rules. [SWAT 2009 theoretical documentation, pp. 524–525](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)

### Related literature

- [Sakaguchi et al. (2014b)](https://doi.org/10.1016/j.agwat.2014.01.009) studied ponded-water management and drainage in a paddy module developed for SWAT.
