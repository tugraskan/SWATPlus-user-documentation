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

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| Daily storage balance | Assembled in sequence. No single balance statement exists; terms are added or removed by the routines below. |
| Direct rainfall | Direct. Added to the incoming hydrograph before routing. |
| Transfers and linked aquifer flow | Direct. Added to the incoming hydrograph before routing. |
| Overbank wetland diversion | Direct. Fills linked wetlands from the incoming hydrograph before routing. |
| Routed outflow and bankfull split | Direct. Released water is removed from storage, and the rest is split at the bankfull volume. |
| Transmission loss and evaporation | Direct, applied in sequence to main-channel water. |
| Gridded groundwater exchange | Partly lost. Exchange routines change channel storage, but routing rewrites it. |

**Initial storage — direct.** For reaches longer than 1 m, [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L208-L251) converts the initial fill fraction to a depth, looks up storage from the rating curve and partitions it between channel and floodplain. Shorter reaches start empty.

**Incoming water.** [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L81-L84) adds pending transfers to the object's inflow:

```fortran
      if (ob(icmd)%trans%flo > 1.e-6) then
        !! add organic mineral
        ht1 = ht1 + ob(icmd)%trans
        ob(icmd)%trans = hz
```

When an aquifer is linked, [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L125-L128) adds the allocated share of baseflow:

```fortran
          aqu_inflo = aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd%flo
          rto = aqu_inflo / ht1%flo
          ob(icmd)%tsin(:) = (1. + rto) * ob(icmd)%tsin(:)
          ht1 = ht1 + aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd
```

The positive-allocation branch divides by the incoming flow before adding the baseflow, so a dry incoming hydrograph can cause division by zero when the subdaily inflow array is rescaled.

**Direct rainfall — direct.** Rain is added only when incoming flow exceeds 1.e-6 m³, after the daily peak is calculated, so rain does not affect the peak ([sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L99-L106)):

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

**Overbank wetland diversion — direct.** Wetlands linked to the floodplain are filled up to their emergency volume from the overbank volume, and the diverted share is removed from the incoming hydrograph ([sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L186-L204)):

```fortran
          wet_fill = wet_ob(iihru)%evol - wet(iihru)%flo
          !! calculate overbank volume left to fill wetland
          flovol_ob = flovol_ob - wet_fill
          if (flovol_ob < 0.) then
            wet_fill = wet_fill + flovol_ob
            flovol_ob = 0.
          end if
          if (ires > 0 .and. wet_fill > 0.) then
            rto = wet_fill / ht1%flo
            rto = Min (1., rto)
            if (rto > 1.e-6) then
              wet(iihru) = wet(iihru) + rto * ht1
              wet_in_d(iihru) = wet_in_d(iihru) + rto * ht1
              hru(iihru)%wet_obank_in = (rto * ht1%flo) / (10. * hru(iihru)%area_ha)
              rto1 = 1. - rto
              ob(icmd)%tsin(:) = rto1 * ob(icmd)%tsin(:)
              ht1 = rto1 * ht1
            end if
          end if
```

**Routing, bankfull split — direct.** After [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) passes control to routing, [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L164-L169) removes each step's release:

```fortran
          rto = outflo / tot_stor(jrch)%flo
          rto = Min (1., rto)
          ht2 = ht2 + rto * tot_stor(jrch)
          ob(icmd)%hyd_flo(1,irtstep) = ob(icmd)%hyd_flo(1,irtstep) + outflo
          !! subtract outflow from total storage
          tot_stor(jrch) = (1. - rto) * tot_stor(jrch)
```

[ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186) then partitions the remainder at the bankfull volume:

```fortran
          if (tot_stor(jrch)%flo > ch_rcurv(jrch)%elev(2)%vol_ch) then
            !! fill channel to bank full if below
            rto = (tot_stor(jrch)%flo - ch_rcurv(jrch)%elev(2)%vol_ch) / tot_stor(jrch)%flo
            fp_stor(jrch) = rto * tot_stor(jrch)
            ch_stor(jrch) = (1. - rto) * tot_stor(jrch)
          else
            ch_stor(jrch) = tot_stor(jrch)
            fp_stor(jrch) = hz
          end if
        
          tot_stor(jrch) = ch_stor(jrch) + fp_stor(jrch)
```

**Transmission loss — direct.** [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L197-L201) limits the loss to available main-channel water. [Line 196](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L196) is overwritten by line 197, so the active loss uses the bankfull width rather than the wetted perimeter. The loss is applied even with gridded groundwater active, in which case the reported conventional seepage is set to zero.

```fortran
        trans_loss = sd_ch(jrch)%chk * sd_ch(jrch)%chl * sd_ch(jrch)%chw * 24.
        trans_loss = Min(trans_loss, ch_stor(jrch)%flo)
        !! subtract transmission loses from outflow
        rto = trans_loss / ch_stor(jrch)%flo
        ch_stor(jrch) = (1. - rto) * ch_stor(jrch)
```

**Evaporation — direct.** [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L216-L223) applies the basin evaporation multiplier to potential evapotranspiration over the bankfull-width surface, limited to the water left in the channel. Floodplain evaporation is handled in the wetland routines.

```fortran
          topw = 1000. * sd_ch(jrch)%chl * sd_ch(jrch)%chw
        !end if
        iwst = ob(icmd)%wst
        !! mm/day * m2 / 1000.
        evap = bsn_prm%evrch * wst(iwst)%weat%pet * topw / 1000.
        evap = Min(evap, ch_stor(jrch)%flo)
        rto = evap / ch_stor(jrch)%flo
        ch_stor(jrch)%flo = (1. - rto) * ch_stor(jrch)%flo
```

**Groundwater exchange.** With `gwflow == 1`, [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L145-L151) calls the exchange routines ([gwflow_channel_exch.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_channel_exch.f90#L90-L111), [gwflow_canal.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_canal.f90#L132-L151), [gwflow_tile.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_tile.f90#L56-L68), [gwflow_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_satexcess.f90#L53-L66)), which update channel storage but leave the combined storage used by routing unchanged. [gwflow_floodplain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_floodplain.f90#L84-L103) does the same for the floodplain. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L75-L88) records separate starting volumes, but routing starts from the existing combined volume, and [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186) rewrites channel storage from the routed remainder. The exchange routines still book their aquifer-side fluxes. The recharge hydrograph assignment is commented out ([sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L495-L500)).

**Water allocation.** A configured withdrawal acts on routed outflow before it is published downstream ([sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L331-L338), [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L72-L85)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming volume $V_{\text{in}}$ | `ht1%flo`, `ob(icmd)%tsin` | Upstream hydrograph, transfers and linked-aquifer flow (m³) |
| Rainfall $V_{\text{rain}}$ | `precip` | Calculated from daily precipitation and channel area (m³) |
| Wetland diversion $V_{\text{wet}}$ | `wet_fill` | Calculated from the emergency volume of linked wetlands (m³) |
| Release $V_{\text{out}}$ | `outflo`, `ht2%flo` | Routing result (m³) |
| Channel and floodplain storage | `ch_stor(jrch)%flo`, `fp_stor(jrch)%flo` | State variables (m³) |
| Transmission loss $V_{\text{seep}}$ | `trans_loss` | Calculated from conductivity, length and bankfull width (m³) |
| Evaporation $V_{\text{evap}}$ | `evap` | Calculated from potential evapotranspiration (m³) |
| Initial fill fraction | `om_init_water(iom_ini)%flo` | [vol](../../../introduction-1/initialization/om_water.ini/vol.md), selected by [cha_ini](../../../introduction-1/channels/channel-lte.cha/cha_ini.md) |
| Reach length | `sd_ch(jrch)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| Bankfull width | `sd_ch(jrch)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) |
| Bed conductivity | `sd_ch(jrch)%chk` | [k](../../../introduction-1/channels/hyd-sed-lte.cha/k.md) |
| Routing method | `bsn_cc%rte` | [rte_cha](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) |
| Gridded groundwater switch | `bsn_cc%gwflow` | [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md) |
| Evaporation multiplier | `bsn_prm%evrch` | [evap_adj](../../../introduction-1/basin-1/parameters.bsn/evap_adj.md) |
| Constants | `1.e-6`, `10.`, `24.`, `1000.` | Built into the code |

### Changes from SWAT 2009

The daily balance extends equation 7:1.8.1 of SWAT 2009 with direct rainfall, groundwater exchange, and transfers to wetlands. In SWAT 2009, the calculation used a separate return-flow term from bank storage and deducted transmission and evaporation losses from the volume routed out of the reach. In the SWAT+ degraded-channel path, those losses come from main-channel water remaining after the routing calculation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, section 7:1.8. The earlier reach balance and the treatment of routed outflow. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=469)
