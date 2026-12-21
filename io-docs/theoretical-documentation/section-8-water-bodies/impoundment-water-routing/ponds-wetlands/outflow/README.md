# Outflow

A pond or wetland temporarily stores surface water. Its outlet determines how much of that storage is retained and how much becomes runoff. In a bunded rice paddy, the outlet crest retains shallow ponding and water above the crest drains at a rate that decreases as the water level falls. In other impoundments, release rules can hold water near a preferred storage level, prescribe a discharge, or spill water above an emergency threshold.

To express a released volume as an equivalent runoff depth, spread it over the entire hydrologic response unit.

$$
R_{\text{out}}=\frac{V_{\text{out}}}{10A} \qquad \text{8:1.2.20}
$$

where:

- $R_{\text{out}}$ is the equivalent runoff depth ($\text{mm}$).
- $V_{\text{out}}$ is released water volume ($\text{m}^3$).
- $A$ is the area of the hydrologic response unit ($\text{ha}$).
- $10$ converts one millimeter over one hectare to cubic meters ($10\,\text{m}^3$).

Release formulations are split across two pages:

- [Paddy Weir and Emergency Spill](paddy-weir-and-emergency-spill.md) — head-dependent weir discharge, emergency spill, and scheduled crest height changes for paddies.
- [Wetland Outflow](wetland-outflow.md) — decision-table release rules for non-paddy ponds and wetlands.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.20 Equivalent runoff depth | $R_{\text{out}} = V_{\text{out}} / (10 A)$ | **Exact match in `wetland_control`** (`surfq(j) = ht2%flo / wsa1` with `wsa1 = 10 * area_ha`) |

The hydrology record name (`wet_dat_c(ires)%hyd`, [hyd](../../../../../introduction-1/wetlands/wetland.wet/hyd.md)) in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L62) and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L179-L193) selects `res_weir_release` (initialized from [weir.res](../../../../../introduction-1/reservoirs/weir.res/README.md); the [weir](../../../../../introduction-1/wetlands/wetland.wet/weir.md) token in `wetland.wet` is unread by `wet_read`) when `hyd == "paddy"`, and otherwise evaluates `conditions` and `res_hydro` via the release table pointer (`wet_dat(ires)%release`, [rel](../../../../../introduction-1/wetlands/wetland.wet/rel.md) -> [res_rel.dtl](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md); see [Impounded and Depressional Areas](../../../../section-6-management-practices/water-management/impounded-depressional-areas.md) for the dispatch block). [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L195-L203) then converts `ht2%flo` into equivalent HRU runoff depth `surfq(j)` (and splits equally into `hhsurfq` when `time%step > 1`):

```fortran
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

### Changes from SWAT 2009

SWAT 2009 documented separate pond and wetland rules. Pond release used a target that depended on flood season and soil water content. Wetland release was keyed to normal and maximum storage. In SWAT+, the release method depends on how the impoundment is configured. The paddy outlet responds to water depth and crest height, while the other impoundments use configurable release rules. [SWAT 2009 theoretical documentation, pp. 524–525](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Texas Water Resources Institute, Technical Report No. 406, §8:1.2.6. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)
- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
