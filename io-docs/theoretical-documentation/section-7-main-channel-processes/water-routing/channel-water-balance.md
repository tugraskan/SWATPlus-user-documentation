# Channel Water Balance

A reach can store water in the main channel and temporarily on its floodplain. Both volumes are inside the reach boundary. Water diverted to a connected wetland crosses that boundary, because the wetland has its own storage and water balance.

Over a day, the change in combined channel and floodplain storage follows conservation of water.

$$
V_{\text{end}} = V_{\text{start}} + V_{\text{in}} + V_{\text{rain}} + V_{\text{gw}} + V_{\text{div}} - V_{\text{wet}} - V_{\text{out}} - V_{\text{seep}} - V_{\text{evap}} \qquad \text{7:1.8.1}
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

Direct rainfall on the channel is added on days with inflow. Its volume is based on the reach length and bankfull top width.

$$
V_{\text{rain}} = P L W_{\text{bf}} \qquad \text{7:1.8.2}
$$

where:

- $V_{\text{rain}}$ is direct channel rainfall (m³).
- $P$ is daily precipitation depth (mm).
- $L$ is reach length (km).
- $W_{\text{bf}}$ is bankfull top width (m).

The kilometer-to-meter and millimeter-to-meter conversions cancel.

The rainfall and wetland exchanges associated with incoming flow are evaluated before routing by the [Variable Storage](variable-storage-routing-method.md) or [Muskingum](muskingum-routing-method.md) method. After each routed release, water remaining above the bankfull storage volume is held on the [floodplain](floodplain-exchange.md). The day's [bed transmission loss](transmission-losses.md) is taken from the remaining main-channel water. [Evaporation](evaporation-losses.md) then draws from what is left in the main channel. Both losses are limited by the water available when they are applied, so neither removes anything after a full release. Neither reduces the outflow already routed that step.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily storage balance | 7:1.8.1 | Extends SWAT 2009 equation 7:1.8.1. Not evaluated as one expression; assembled in sequence during the day. |
| Direct rainfall | 7:1.8.2 | Direct, added to the incoming hydrograph before routing on days with inflow. |

**Daily storage balance — assembled sequentially.** For reaches longer than 1 m, [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L208-L251) initializes storage from the fill fraction and partitions it at the bankfull volume; shorter reaches start empty. On each day, [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L81-L84) adds pending managed transfers to the incoming hydrograph:

```fortran
      if (ob(icmd)%trans%flo > 1.e-6) then
        !! add organic mineral
        ht1 = ht1 + ob(icmd)%trans
        ob(icmd)%trans = hz
```

This addition does not update the subdaily inflow array. When the channel has one routing step, [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L113-L115) then copies the combined volume into that step, so the transfer is routed. With more than one step, [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L109-L123) adds only the volumes held in the array to storage.

A linked aquifer adds its baseflow share to the incoming water, and gridded groundwater changes the stored water. Both are described under [Aquifer-Channel Linkage](aquifer-channel-linkage.md). Routing then [rebuilds channel storage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186) from the combined storage.

[sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) then calls the channel sediment/overbank routine and the shared router, which execute wetland diversion ([Floodplain Exchange](floodplain-exchange.md)), downstream release ([Variable Storage Routing Method](variable-storage-routing-method.md) or [Muskingum Routing Method](muskingum-routing-method.md)), bankfull storage split, [transmission loss](transmission-losses.md), and [evaporation](evaporation-losses.md) in sequence. Any configured water-allocation withdrawal acts on routed outflow afterward ([sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L331-L338), [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L72-L85)).

**Direct rainfall $V_{\text{rain}}$ — direct.** When incoming flow exceeds `1.e-6` m³, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L99-L106) adds precipitation over reach length times bankfull width after peak flow is estimated:

```fortran
      !! add precip to inflow - km * m * 1000 m/km * ha/10000 m2 = ha
      ch_wat_d(ich)%area_ha = sd_ch(ich)%chl * sd_ch(ich)%chw / 10.
      !! m3 = 10. * mm * ha
      precip = 10. * wst(iwst)%weat%precip * ch_wat_d(ich)%area_ha
      ch_wat_d(ich)%precip = precip
      rto = precip / ht1%flo
      ob(icmd)%tsin(:) = (1. + rto) * ob(icmd)%tsin(:)
      ht1%flo = ht1%flo + precip
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $V_{\text{start}}$, $V_{\text{end}}$ | `ch_stor%flo + fp_stor%flo` | Initialized via [vol](../../../introduction-1/initialization/om_water.ini/vol.md) / [cha_ini](../../../introduction-1/channels/channel-lte.cha/cha_ini.md); updated across substeps |
| $V_{\text{in}}$ | `ht1%flo` | Upstream hydrograph on entry; the code then adds transfers, aquifer flow and direct rain to the same variable (m³) |
| $V_{\text{rain}}$ | `precip` | Calculated from $P$, $L$, and $W_{\text{bf}}$ via `ch_wat_d(ich)%area_ha` (`len * wd / 10.`) and `10.` m³/(mm·ha) (m³) |
| $P$ | `wst(iwst)%weat%precip` | Daily weather-station precipitation (mm) |
| $L$ | `sd_ch(ich)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| $W_{\text{bf}}$ | `sd_ch(ich)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) |
| $V_{\text{gw}}$ | `aqu_inflo`, `gwflow` terms | [Aquifer–Channel Linkage](aquifer-channel-linkage.md); gridded exchange gated by [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md) |
| $V_{\text{div}}$ | `ob(icmd)%trans%flo`, withdrawal | Pending transfers added at entry; allocation withdrawals deducted from outflow |
| $V_{\text{wet}}$ | `wet_fill` | [Floodplain Exchange](floodplain-exchange.md) |
| $V_{\text{out}}$ | `outflo`, `ht2%flo` | [Variable Storage](variable-storage-routing-method.md) or [Muskingum](muskingum-routing-method.md) via [rte_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) |
| $V_{\text{seep}}$ | `trans_loss` | [Transmission Losses](transmission-losses.md) |
| $V_{\text{evap}}$ | `evap` | [Evaporation Losses](evaporation-losses.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Transfers are not routed in sub-daily runs:** When a channel has more than one routing step, [`ch_rtmusk.f90#L109-L123`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L109-L123) adds only the volumes held in the sub-daily inflow array, so managed transfers do not reach channel storage (from source reading).
* **Gridded groundwater change is overwritten:** [`ch_rtmusk.f90#L176-L186`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186) rebuilds channel storage from the combined storage, discarding the gridded groundwater change while the reach holds water (from source reading).
* **Withdrawals keep the loads:** A water-allocation withdrawal in [`wallo_withdraw.f90#L72-L85`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L72-L85) reduces the outflow volume but leaves its sediment and nutrient loads unchanged (from source reading).

</details>

### Changes from SWAT 2009

- The balance adds direct rainfall and transfers to linked wetlands.
- Return flow from bank storage is gone. Linked aquifers and gridded groundwater supply the groundwater exchange.
- Seepage and evaporation come out of the water left in the channel after routing. SWAT 2009 subtracted them from the routed outflow.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:1.8, equation 7:1.8.1, p. 441. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=469)
