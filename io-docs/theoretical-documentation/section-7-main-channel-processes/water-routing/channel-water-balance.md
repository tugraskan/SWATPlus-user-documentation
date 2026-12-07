# Channel Water Balance

A reach can store water in the main channel and temporarily on its floodplain. Both volumes are inside the reach boundary. Water diverted to a connected wetland crosses that boundary, because the wetland has its own storage and water balance.

Over a day, the change in combined channel and floodplain storage follows conservation of water.

$$
V_{\text{end}} = V_{\text{start}} + V_{\text{in}} + V_{\text{rain}} + V_{\text{gw}} + V_{\text{div}} - V_{\text{wet}} - V_{\text{out}} - V_{\text{seep}} - V_{\text{evap}}
$$

where

- $V_{\text{end}}$ is the combined channel and floodplain storage at the end of the day (m³).
- $V_{\text{start}}$ is the combined storage at the beginning of the day (m³).
- $V_{\text{in}}$ is the incoming volume from upstream reaches and other connected objects, such as hillslopes or drains (m³).
- $V_{\text{rain}}$ is direct precipitation on the channel (m³).
- $V_{\text{gw}}$ is net groundwater exchange apart from the separately calculated bed transmission loss, positive for a gain to the reach (m³).
- $V_{\text{div}}$ is net managed transfer, positive for additions and negative for withdrawals (m³).
- $V_{\text{wet}}$ is water diverted to linked floodplain wetlands (m³).
- $V_{\text{out}}$ is the downstream release after any withdrawal from the routed outflow (m³).
- $V_{\text{seep}}$ is the conventional transmission loss from the channel bed (m³).
- $V_{\text{evap}}$ is evaporation from the channel surface (m³).

The day's direct rainfall volume is based on the reach length and bankfull top width.

$$
V_{\text{rain}} = P L W_{\text{bf}}
$$

where $V_{\text{rain}}$ is direct channel rainfall (m³), $P$ is daily precipitation depth (mm), $L$ is reach length (km), and $W_{\text{bf}}$ is bankfull top width (m). The kilometre-to-metre and millimetre-to-metre conversions cancel.

The rainfall and wetland exchanges associated with incoming flow are evaluated before the [routing step](muskingum-routing-method.md). After each routed release, water remaining above the bankfull storage volume is held on the [floodplain](floodplain-exchange.md). The day's [bed transmission loss](transmission-losses.md) is taken from the remaining main-channel water. [Evaporation](evaporation-losses.md) then draws from what is left in the main channel. Both losses are limited by the water available when they are applied.

### Source Code Implementation

For reaches longer than 1 m, [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L208-L251) multiplies the initial fill fraction by bankfull depth, looks up storage by depth, and initializes the channel and floodplain compartments. Shorter reaches and reaches exactly 1 m long start with zero storage in both compartments.

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L61-L128) starts `ht1` from `ob(icmd)%hin`, adds pending transfers above `1.e-6` m³, and adds the allocated fraction of baseflow from a linked geomorphic aquifer. The positive allocation branch divides by `ht1%flo` before adding the baseflow, so a dry incoming hydrograph can cause division by zero when rescaling `tsin`.

With `gwflow == 1`, the calls in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L145-L151) update `ch_stor` through [`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_channel_exch.f90#L90-L111), [`gwflow_canal.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_canal.f90#L132-L151), [`gwflow_tile.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_tile.f90#L56-L68), and [`gwflow_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_satexcess.f90#L53-L66). The floodplain exchange can also update `ch_stor` before routing through [`gwflow_floodplain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_floodplain.f90#L84-L103). These updates leave `tot_stor` untouched. [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L75-L88) records the separate starting volumes, but [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L109-L124) routes from the existing `tot_stor`. Where routing reaches the storage split, [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L163-L186) rewrites `ch_stor` from the routed remainder, discarding the pre-routing storage change from the reach calculation. The exchange routines still book their aquifer-side fluxes.

[`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L81-L109) adds rain to `ht1%flo` and rescales `tsin` only when incoming `ht1%flo` exceeds `1.e-6` m³. It calculates peak flow before adding the rain. [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205) then deducts any wetland fill before [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) passes control to routing.

[`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L109-L186) adds inflow by routing substep using `tsin`, deducts routed flow, and splits the remainder at the second rating-curve point's channel volume. [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L192-L227) deducts bed transmission loss and evaporation in sequence. The bed loss uses bankfull width and is deducted even with gridded groundwater active, in which case the conventional seepage field `ch_wat_d(ich)%seep` is set to zero. The recharge hydrograph assignment is commented out in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L495-L500). A configured water-allocation withdrawal acts on routed outflow before it is published downstream, as shown in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L331-L338) and [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L72-L85).

| Input | How SWAT+ uses it |
| --- | --- |
| [`cha_ini`](../../../introduction-1/channels/channel-lte.cha/cha_ini.md) | Selects the channel initialization record, which points to the organic-mineral water initialization set. |
| [`vol`](../../../introduction-1/initialization/om_water.ini/vol.md) | Sets the initial depth as a fraction of bankfull depth. The rating curve converts that depth to storage. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length in km used for rating-curve storage and the area for rainfall, bed loss, and evaporation. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull top width used for rainfall, bed loss, and evaporation. |
| [`k`](../../../introduction-1/channels/hyd-sed-lte.cha/k.md) | Bed hydraulic conductivity used to calculate conventional transmission loss. |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Selects Muskingum at `1` and variable-storage routing otherwise in `ch_rtmusk`. |
| [`gwflow`](../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Enables gridded groundwater exchange at `1` and zeros the conventional seepage reporting field. |
| [`evap_adj`](../../../introduction-1/basin-1/parameters.bsn/evap_adj.md) | Supplies `bsn_prm%evrch`, the multiplier applied to potential evapotranspiration over the channel. |

### Changes from SWAT 2009

The daily balance extends equation 7:1.8.1 of SWAT 2009 with direct rainfall, groundwater exchange, and transfers to wetlands. In SWAT 2009, the calculation used a separate return-flow term from bank storage and deducted transmission and evaporation losses from the volume routed out of the reach. In the SWAT+ degraded-channel path, those losses come from main-channel water remaining after the routing calculation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, section 7:1.8. The earlier reach balance and the treatment of routed outflow. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=469)
