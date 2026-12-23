# Section 7: Main Channel Processes

A reach connects upstream channels and the surrounding landscape to the next downstream part of the river network. After runoff enters a reach, the water level changes with the balance of inflow, outflow and exchange with the surroundings. Water temporarily held in the channel or on the floodplain can delay downstream flow and reduce the peak of a flood.

The same increase in flow that raises the water level can mobilize sediment from the bed and banks. Some sediment settles when the flow slows, including when water spreads across the floodplain. Dissolved substances travel with the water, while sediment can carry attached constituents. Water temperature, residence time and exchanges with the bed help control how constituents change along the reach.

- [Water Routing](water-routing/README.md) covers channel and floodplain storage, downstream flow, water losses and stream temperature.
- [Sediment Routing](sediment-routing/README.md) covers erosion, in-channel deposition and floodplain trapping.
- [In-Stream Nutrient Processes](in-stream-nutrient-processes/README.md), [In-Stream Pesticide Transformations](in-stream-pesticide-transformations/README.md), [Bacteria Routing](bacteria-routing/README.md), and [Heavy Metal Routing](heavy-metal-routing.md) describe constituent processes.

### Source Code Implementation

**Classification: Structural evolution (object-based `chandeg` dispatch via `sd_channel_control3` calling floodplain/channel sediment, Muskingum/variable-storage routing, and flow-gated constituent transport).**

For `chandeg` reaches longer than 0.001 km, [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L374-L381) invokes [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L170) (owned in [Water Routing](water-routing/README.md) and [Sediment Routing](sediment-routing/README.md) for `sd_channel_sediment3` and `ch_rtmusk` dispatch at lines 166–170; shorter artificial reaches bypass routing). The legacy `chan` dispatch is commented out in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L305-L310). Later in the reach controller, [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L192-L201) gates constituent transformations on positive inflow (`ht1%flo > 1.e-6`) and interpolates hydraulic geometry before calling water-quality (`ch_watqual4`), pesticide (`ch_rtpest`), pathogen (`ch_rtpath`), and stream temperature (`ch_temp`, lines 356–357):

```fortran
      !! don't route constituents if flow is zero
      if (ht1%flo > 1.e-6) then

        jnut = sd_dat(ich)%nut
        ben_area = sd_ch(ich)%chw * sd_ch(ich)%chl

        !! compute max flow depth and corresponding travel time during day
        inflo_rate = ht3%flo / 86400.
        call rcurv_interp_flo (jrch, inflo_rate)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Reach dispatch | `chandeg` -> `sd_channel_control3` (`chl > 1.e-3` km) | Input in [`channel-lte.cha`](../../introduction-1/channels/channel-lte.cha/README.md) |
| Hydraulics & sediment | `sd_ch` / `sd_dat` (`hyd-sed-lte.cha`, `sed_nut.cha`) | [`hyd-sed-lte.cha`](../../introduction-1/channels/hyd-sed-lte.cha/README.md), [`sed_nut.cha`](../../introduction-1/channels/sed_nut.cha/README.md) (`sd_channel_sediment3` / `ch_rtmusk` at lines 166–170) |
| Routing method switch | `bsn_cc%rte_cha` (`0` = Variable Storage, `1` = Muskingum) | [`rte_cha`](../../introduction-1/basin-1/codes.bsn/rte_cha.md) in `codes.bsn` |
| Constituent gate & interpolation | `ht1%flo > 1.e-6`, `rcurv_interp_flo`, `ben_area` | Gates `ch_watqual4`, `ch_rtpest`, `ch_rtpath`, and `ch_temp` in `sd_channel_control3` |

### Changes from SWAT 2009

SWAT 2009 described reaches within a subbasin-based routing structure. SWAT+ represents reaches as spatial objects with explicit connections to other objects. In the pinned implementation, the reach controller couples water routing to floodplain sediment trapping and can transfer overbank water into connected landscape wetlands ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137-L205)).

### Related literature

- Bieger, K., et al. (2017). *Introduction to SWAT+, a Completely Restructured Version of the Soil and Water Assessment Tool*. Describes the spatial objects and their connections. [Journal of the American Water Resources Association](https://doi.org/10.1111/1752-1688.12482).
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, Section 7. [SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=453).
