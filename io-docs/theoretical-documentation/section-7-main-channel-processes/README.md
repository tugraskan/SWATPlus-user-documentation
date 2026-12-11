# Section 7: Main Channel Processes

<figure><img src="../../.gitbook/assets/image (4).png" alt=""><figcaption></figcaption></figure>

A reach connects upstream channels and the surrounding landscape to the next downstream part of the river network. After runoff enters a reach, the water level changes with the balance of inflow, outflow and exchange with the surroundings. Water temporarily held in the channel or on the floodplain can delay downstream flow and reduce the peak of a flood.

The same increase in flow that raises the water level can mobilize sediment from the bed and banks. Some sediment settles when the flow slows, including when water spreads across the floodplain. Dissolved substances travel with the water, while sediment can carry attached constituents. Water temperature, residence time and exchanges with the bed help control how constituents change along the reach.

- [Water Routing](water-routing/README.md) covers channel and floodplain storage, downstream flow, water losses and stream temperature.
- [Sediment Routing](sediment-routing/README.md) covers erosion, in-channel deposition and floodplain trapping.
- [In-Stream Nutrient Processes](in-stream-nutrient-processes/README.md), [In-Stream Pesticide Transformations](in-stream-pesticide-transformations/README.md), [Bacteria Routing](bacteria-routing/README.md), and [Heavy Metal Routing](heavy-metal-routing.md) describe constituent processes.

### Source Code Implementation

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L374-L381) dispatches `chandeg` reaches longer than 0.001 km to [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L170); at or below that length, the connector forwards the incoming hydrograph without running the reach controller:

```fortran
          case ("chandeg")  !swatdeg channel
            isdch = ob(icmd)%num
            isd_chsur = ob(icmd)%props2
            if (sd_ch(isdch)%chl > 1.e-3) then
              call sd_channel_control3
            else
                !! artificial channel - length=0 - no transformations
                ob(icmd)%hd(1) = ob(icmd)%hin
```

The legacy `chan` dispatch is commented out in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L305-L310). Inside the active controller, [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L170) assembles inflow and groundwater exchanges, then calls [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L82-L294) (for direct precipitation, overbank floodplain trapping, wetland diversion, bank erosion, and channel deposition) and [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L128-L190) (for water and mass routing plus channel/floodplain partitioning) at [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170):

```fortran
      !! compute flood plain deposition and channel erosion   
      call sd_channel_sediment3
        
      !! call Muskingum and variable storage coefficient flood routing method
      call ch_rtmusk
```

Later in the day, [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L192-L269) invokes water-quality, pesticide, and pathogen routines when `ht1%flo > 1.e-6`, and calls [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L1-L12) for stream temperature at [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L356-L360).

| Input | How SWAT+ uses it |
| --- | --- |
| [`channel-lte.cha`](../../introduction-1/channels/channel-lte.cha/README.md) | Names the initial state, hydraulic and sediment record, and nutrient record for each reach. |
| [`hyd-sed-lte.cha`](../../introduction-1/channels/hyd-sed-lte.cha/README.md) | Supplies reach dimensions, longitudinal slope, roughness, seepage conductivity, clay fraction and dry bulk density. |
| [`sed_nut.cha`](../../introduction-1/channels/sed_nut.cha/README.md) | Supplies the peak-flow ratio, deposition enrichment factors, sediment fraction used in bed and bank calculations, and bed erosion exponent. The reader matches the record name to the hydraulic record name ([`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L275-L289)). The daily sediment routine overwrites the trapping efficiency calculated from `fp_inun_days` before applying it ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137-L156)). |
| [`rte_cha`](../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Selects Variable Storage (0) or Muskingum (1) routing. |

### Changes from SWAT 2009

SWAT 2009 described reaches within a subbasin-based routing structure. SWAT+ represents reaches as spatial objects with explicit connections to other objects. In the pinned implementation, the reach controller couples water routing to floodplain sediment trapping and can transfer overbank water into connected landscape wetlands ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137-L205)).

### Related literature

- Bieger, K., et al. (2017). *Introduction to SWAT+, a Completely Restructured Version of the Soil and Water Assessment Tool*. Describes the spatial objects and their connections. [Journal of the American Water Resources Association](https://doi.org/10.1111/1752-1688.12482).
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, Section 7. [SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=453).
