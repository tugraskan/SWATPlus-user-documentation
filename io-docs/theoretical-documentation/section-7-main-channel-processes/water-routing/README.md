# Water Routing

Water entering a stream reach from upstream channels, hillslope runoff, tile drainage, groundwater discharge, direct precipitation, and water transfers is routed downstream while accounting for open-channel storage, floodplain detention, transmission seepage, evaporation, and stream thermal energy exchange.

Topics covered in this subchapter:

- [Channel Characteristics](channel-characteristics.md) — trapezoidal bankfull geometry, floodplain dimensions, and Manning's hydraulic properties.
- [Flow Rate and Velocity](flow-rate-and-velocity.md) — Manning's equation, peak discharge scaling, travel time, and rating-curve interpolation.
- [Channel Water Balance](channel-water-balance.md) — daily continuity across channel and floodplain storages.
- [Variable Storage Routing Method](variable-storage-routing-method.md) — kinematic storage-coefficient routing.
- [Muskingum Routing Method](muskingum-routing-method.md) — prism-and-wedge linear storage routing with substep stability control.
- [Transmission Losses](transmission-losses.md) — seepage through the channel bed and banks in losing reaches.
- [Evaporation Losses](evaporation-losses.md) — free-surface evaporation from active channel water area.
- [Floodplain Exchange](floodplain-exchange.md) — overbank stage partitioning and water transfer into linked floodplain wetlands.
- [Aquifer-Channel Linkage](aquifer-channel-linkage.md) — 1D shallow aquifer and 2D groundwater exchange fluxes.
- [Stream Temperature](stream-temperature.md) — lagged component thermal mixing and equilibrium surface heat exchange.

### Source Code Implementation

Daily channel water routing is orchestrated by [`sd_channel_control3.f90#L62-L175`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L175), which aggregates inflows and groundwater exchange, passes overbank hydrology and direct precipitation through [`sd_channel_sediment3.f90#L85-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L85-L205), and executes storage routing, transmission loss, and evaporation inside [`ch_rtmusk.f90#L78-L231`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L78-L231). Both routing methods (`rte_cha = 1` for Muskingum and `rte_cha = 0` for Variable Storage) share the substepped loop in [`ch_rtmusk.f90#L146-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L146-L162), while standalone `ch_rtday.f90` is uncalled.

```fortran
            !! save inflow/outflow volumes for next time step (and day) for Muskingum
            sd_ch(jrch)%in1_vol = inflo
            sd_ch(jrch)%out1_vol = outflo
          else

            !! Variable Storage Coefficient method - sc=2*dt/(2*ttime+dt) - ttime=(in2+out1)/2
            scoef = dthr / (ch_rcurv(jrch)%in2%ttime + ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = bsn_prm%scoef * 2. * dthr / (2.* ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = Min (scoef, 1.)
            outflo = scoef * tot_stor(jrch)%flo
          end if
          
          !! compute outflow rating curve for next time step
          outflo_rate = outflo / dts      !convert to cms
          call rcurv_interp_flo (jrch, outflo_rate)
          ch_rcurv(jrch)%out2 = rcurv
 
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`channel-lte.cha`](../../../introduction-1/channels/channel-lte.cha/README.md) | Assigns hydraulic/sediment (`hyd`) and initialization (`init`) pointers for each channel |
| [`hyd-sed-lte.cha`](../../../introduction-1/channels/hyd-sed-lte.cha/README.md) | Defines trapezoidal geometry, floodplain roughness/slope, Manning's $n$, and hydraulic conductivity |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Switches between Variable Storage (`0`) and Muskingum (`1`) inside `ch_rtmusk` |
