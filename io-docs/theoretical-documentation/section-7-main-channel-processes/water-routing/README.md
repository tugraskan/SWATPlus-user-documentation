# Water Routing

Open-channel flow has a free surface exposed to the atmosphere. As inflow rises, water first accumulates in the reach and raises the water level. The change in depth affects the cross-sectional area and hydraulic radius, which, together with slope and roughness, govern the discharge a reach can convey. When water spreads onto a floodplain, the extra storage can slow the passage of a flood. Water can also enter from the surrounding landscape, groundwater or direct rainfall, and leave through seepage, evaporation or water transfers.

Routing estimates how an incoming hydrograph changes as it travels downstream. Variable Storage estimates the fraction of available water released over a time step from the travel time through the reach. Muskingum relates stored water to a weighted combination of inflow and outflow. This allows the same outflow to be associated with different storage on the rising and falling limbs of a flood hydrograph.

- [Channel Characteristics](channel-characteristics.md) and [Flow Rate and Velocity](flow-rate-and-velocity.md) connect water depth, cross-section geometry and Manning's equation.
- [Channel Water Balance](channel-water-balance.md) accounts for water entering, leaving and stored in the reach.
- [Variable Storage Routing Method](variable-storage-routing-method.md) and [Muskingum Routing Method](muskingum-routing-method.md) describe how downstream discharge is calculated.
- [Transmission Losses](transmission-losses.md), [Evaporation Losses](evaporation-losses.md), [Floodplain Exchange](floodplain-exchange.md), and [Aquifer-Channel Linkage](aquifer-channel-linkage.md) cover exchanges with the bed, atmosphere, floodplain and aquifer.
- [Stream Temperature](stream-temperature.md) covers inflow mixing and heat exchange.

### Source Code Implementation

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L170) adds transfers and linked-aquifer flow to the incoming hydrograph. When gridded groundwater is active, it also applies the [groundwater exchanges](aquifer-channel-linkage.md) to reach storage, which routing later repartitions. Before routing, [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L82-L106) adds direct precipitation when `ht1%flo > 1.e-6`, using bankfull width times reach length for the exposed area, and can also transfer overbank water to linked wetlands ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137-L205)). [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) then dispatches sediment processing and flood routing:

```fortran
      !! compute flood plain deposition and channel erosion   
      call sd_channel_sediment3
        
      !! call Muskingum and variable storage coefficient flood routing method
      call ch_rtmusk
```

Both routing methods execute in the substep loop of [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L90-L190), where the assignment from `ob(icmd)%tsin(irtstep)` divided by the substep count supersedes the earlier daily inflow assignment. Within that loop, [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L156) selects Muskingum (`bsn_cc%rte == 1`) or Variable Storage (where the second `scoef` line using `ch_rcurv(jrch)%out1%ttime` and `bsn_prm%scoef` overwrites the two-travel-time expression above it):

```fortran
          if (bsn_cc%rte == 1) then
          !! Muskingum flood routing method
            outflo = sd_ch(jrch)%msk%c1 * inflo + sd_ch(jrch)%msk%c2 * sd_ch(jrch)%in1_vol +     &
                                                sd_ch(jrch)%msk%c3 * sd_ch(jrch)%out1_vol
            outflo = Min (outflo, tot_stor(jrch)%flo)
            outflo = Max (outflo, 0.)
               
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
```

After release, [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L175-L225) places storage above bankfull into `fp_stor`, deducts conductivity-based seepage using bankfull width before the GWFlow reporting check, and limits evaporation to remaining main-channel storage. The standalone daily routine [`ch_rtday.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtday.f90#L1-L15) has no callers in the pinned source.

| Input | How SWAT+ uses it |
| --- | --- |
| [`channel-lte.cha`](../../../introduction-1/channels/channel-lte.cha/README.md) | Assigns each reach its hydraulic and sediment record and its initial state. |
| [`hyd-sed-lte.cha`](../../../introduction-1/channels/hyd-sed-lte.cha/README.md) | Supplies dimensions, bank and floodplain side-slope inputs, roughness and bed hydraulic conductivity. |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Selects Muskingum at 1 or Variable Storage at 0. |
| [`scoef`](../../../introduction-1/basin-1/parameters.bsn/scoef.md) | Multiplies the Variable Storage coefficient before the upper limit is applied. |

### Changes from SWAT 2009

Both routing methods carry over from SWAT 2009. SWAT+ runs them in a shared routing loop and obtains hydraulic properties and travel time from a reach rating curve. For the Variable Storage coefficient, the pinned code uses the previous outflow travel time and a basin multiplier.

### Related literature

- Chow, V. T., D. R. Maidment, and L. W. Mays (1988). *Applied Hydrology*. McGraw-Hill. Covers open-channel flow and flood routing.
- Williams, J. R. (1969). Flood routing with variable travel time or variable storage coefficients. *Transactions of the ASAE* 12(1), 100–103. Describes the Variable Storage method.
- Neitsch, S. L., et al. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, Chapter 7:1. [SWAT 2009 water routing](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=456).
