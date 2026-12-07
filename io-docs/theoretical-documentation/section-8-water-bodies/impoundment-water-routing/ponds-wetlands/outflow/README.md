# Outflow

A pond or wetland temporarily stores surface water. Its outlet determines how much of that storage is retained and how much becomes runoff. In a bunded rice paddy, the outlet crest retains shallow ponding and water above the crest drains at a rate that decreases as the water level falls. In other impoundments, release rules can hold water near a preferred storage level, prescribe a discharge, or spill water above an emergency threshold.

To express a released volume as an equivalent runoff depth, spread it over the entire hydrologic response unit.

$$
R_{\text{out}}=\frac{V_{\text{out}}}{10A}
$$

where $R_{\text{out}}$ is the equivalent runoff depth ($\text{mm}$), $V_{\text{out}}$ is released water volume ($\text{m}^3$), and $A$ is the area of the hydrologic response unit ($\text{ha}$). One millimetre of water spread over one hectare has a volume of $10\,\text{m}^3$.

[Wetland and Paddy Outflow](wetland-outflow.md) explains how the outlet determines the daily release and how a scheduled crest adjustment changes ponding.

### Source Code Implementation

The hydrology record name in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L196) selects `res_weir_release` for `paddy`. Otherwise the routine evaluates `conditions` and calls `res_hydro` with the wetland’s principal and emergency storage. The controller converts the resulting `ht2%flo` to `surfq(j)` using the full HRU area. When `time%step > 1`, it divides that daily depth equally among the `hhsurfq` intervals. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L52-L62), [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L195-L205)

For positive `ht2%flo`, the HRU controller converts that volume to `wet_outflow`, adds it directly to `qday` and `qdr(j)`, and clears `ht2%flo`. The surface runoff lag then recomputes `qday` from storage fed by `surfq` or `hhsurfq`, and the controller recomputes `qdr(j)` using the lagged runoff. The direct additions are overwritten, while the outlet release remains an input to the lag. The HRU water balance records `wet_outflow` separately in `hwb_d(j)%wet_out`. Soil-water routing can also add saturation excess to `ht2%flo` and `surfq` when the wetland crest is below 1 mm, after the wetland controller has saved its outlet hydrograph on reporting days. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L334-L365), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L626-L635), [`sq_surfst.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_surfst.f90#L45-L69), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L654-L659), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L743-L751), [`swr_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L81-L92), [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L270-L274)

| Input | How SWAT+ uses it |
| --- | --- |
| [`hyd`](../../../../../introduction-1/wetlands/wetland.wet/hyd.md) | The hydrology record name `paddy` selects the paddy weir routine. Other names select release through the decision table. |
| [`rel`](../../../../../introduction-1/wetlands/wetland.wet/rel.md) | Names the `res_rel.dtl` table used for non-paddy release. |
| [`weir`](../../../../../introduction-1/wetlands/wetland.wet/weir.md) | Trailing example column. The wetland reader discards it, so it cannot assign a weir. |
| [`res_rel.dtl`](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Supplies the release conditions and actions for non-paddy impoundments. |
| [`weir.res`](../../../../../introduction-1/reservoirs/weir.res/README.md) | Supplies the initial crest height and the rating parameters for weir discharge. A scheduled operation can set a different crest height and select a rating record by name. |

### Changes from SWAT 2009

SWAT 2009 documented separate pond and wetland rules. Pond release used a target that depended on flood season and soil water content. Wetland release was keyed to normal and maximum storage. In SWAT+, the release method depends on how the impoundment is configured. The paddy outlet responds to water depth and crest height, while the other impoundments use configurable release rules. [SWAT 2009 theoretical documentation, pp. 524–525](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=553)

### Related literature

- [Sakaguchi et al. (2014)](https://doi.org/10.1016/j.agwat.2014.01.009) studied ponded-water management and drainage in a paddy module developed for SWAT.
