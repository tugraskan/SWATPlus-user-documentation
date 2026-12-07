# Section 7: Main Channel Processes

<figure><img src="../../.gitbook/assets/image (4).png" alt=""><figcaption></figcaption></figure>

Flow in a watershed is classified as either overland (hillslope) flow or channelized reach flow. The primary physical distinction is that open-channel storage and its attenuation of discharge rates are explicitly tracked once runoff enters the stream network.

Main channel processes simulated in a reach segment include:

- **Water routing and reach water balance:** [Water Routing](water-routing/README.md) tracks upstream inflows, lateral groundwater and aquifer contributions, direct precipitation, water transfers, transmission losses, evaporation, floodplain storage exchange, and outflow attenuation via the [Variable Storage](water-routing/variable-storage-routing-method.md) or [Muskingum](water-routing/muskingum-routing-method.md) routing methods, alongside [Stream Temperature](water-routing/stream-temperature.md).
- **Sediment transport and morphology:** [Sediment Routing](sediment-routing/README.md) tracks suspended sediment routing, overbank floodplain trapping, wetland sediment diversions, cohesive bank erosion, in-channel deposition, and bed incision.
- **Water quality constituents:** [In-Stream Nutrient Processes](in-stream-nutrient-processes/README.md), [In-Stream Pesticide Transformations](in-stream-pesticide-transformations/README.md), [Bacteria Routing](bacteria-routing/README.md), and [Heavy Metal Routing](heavy-metal-routing.md).

### Source Code Implementation

In SWAT+ (`43ce5456`), channel objects (`"chandeg"`) are dispatched from [`command.f90#L374-L408`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L374-L408) to [`sd_channel_control3.f90#L1-L500`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L1-L500) whenever the channel length exceeds $10^{-3}\text{ km}$; shorter reaches bypass in-stream transformations as artificial zero-length connectors. Legacy `"chan"` dispatch (`!case ("chan")` / `!call channel_control`) is commented out in [`command.f90#L305-L310`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L305-L310), and `ch_rtday.f90` is uncalled.

```fortran
          case ("chandeg")  !swatdeg channel
            isdch = ob(icmd)%num
            isd_chsur = ob(icmd)%props2
            if (sd_ch(isdch)%chl > 1.e-3) then
              call sd_channel_control3
            else
                !! artificial channel - length=0 - no transformations
                ob(icmd)%hd(1) = ob(icmd)%hin
                
                ch_in_d(isdch) = ht1                        !set inflow om hydrograph
```

Each active daily reach step in [`sd_channel_control3.f90#L62-L360`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L360) executes in a fixed sequence: (1) accumulate incoming hydrographs, direct transfers, and linked aquifer or 2D `gwflow` exchanges; (2) compute overbank floodplain deposition, wetland filling, bank erosion, and channel deposition in [`sd_channel_sediment3.f90#L1-L327`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L1-L327); (3) route water and suspended constituents through channel and floodplain storage in [`ch_rtmusk.f90#L1-L254`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L1-L254) (which implements both Muskingum when `rte_cha = 1` and Variable Storage when `rte_cha = 0`); and (4) update stream temperature in [`ch_temp.f90#L1-L464`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L1-L464).

| Input | How SWAT+ uses it |
| --- | --- |
| [`channel-lte.cha`](../../introduction-1/channels/channel-lte.cha/README.md) | Links each channel object to its initial state, hydraulic/sediment, and nutrient parameter records |
| [`hyd-sed-lte.cha`](../../introduction-1/channels/hyd-sed-lte.cha/README.md) | Supplies reach dimensions, slope, Manning's $n$, seepage conductivity, clay fraction, and bulk density |
| [`sed_nut.cha`](../../introduction-1/channels/sed_nut.cha/README.md) | Supplies peak-flow ratio, deposition enrichment ratios, wash-load/deposition fraction, and bed exponent |
| [`rte_cha`](../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Selects Variable Storage (`0`) or Muskingum (`1`) routing inside `ch_rtmusk` |
