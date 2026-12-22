# Sediment Routing

Sediment entering a reach can leave in downstream flow, remain suspended in stored water, or settle on the floodplain. The channel itself can supply sediment when flow erodes its banks. Some of the fresh bank material settles within the reach, reducing the amount available for downstream transport. Connected wetlands can receive part of the remaining suspended load with overbank water.

The daily calculation estimates the flood peak from incoming water and uses a rating curve to relate discharge to flow velocity. It evaluates deposition and erosion before routing the remaining suspended load with the water. Potential bed incision is tracked separately from the suspended sediment budget.

- [Overbank Flow and Floodplain Deposition](overbank-flow-and-floodplain-deposition.md) describes exponential floodplain trapping of sediment and particulate nutrients. The [peak discharge](../water-routing/flow-rate-and-velocity.md) and [overbank water partitioning](../water-routing/floodplain-exchange.md) that drive it are described with water routing.
- [Bank Erosion and Channel Deposition](bank-erosion-and-channel-deposition.md) describes cohesive bank retreat and local fresh-bank sediment redeposition.
- [Potential Bed Incision](potential-bed-incision.md) describes the slope and velocity thresholds used for bed-incision diagnostics.
- [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md) describes the suspended sediment budget, wetland diversion, and the mass carried by outflow and seepage.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Channel dispatch | Not an equation | **SWAT+ addition**. Reaches of 0.001 km or shorter pass the incoming hydrograph through. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L374-L381) |
| Order of sediment processes | Not an equation | **SWAT+ addition**. Exchanges act on the incoming load before water routing. [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L81-L82) |
| Stream-power transport capacity | Not an equation | **Not implemented**. No active calculation limits the load by transport capacity. |

[command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L374-L381) dispatches to the degradation-reach controller when channel length exceeds 0.001 km. At or below that length the incoming hydrograph passes through.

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

The controller [records the incoming load](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L153-L157). [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) then runs the sediment–nutrient exchanges and routes the adjusted hydrograph with the Muskingum or variable-storage method.

```fortran
      !! compute flood plain deposition and channel erosion
      call sd_channel_sediment3

      !! call Muskingum and variable storage coefficient flood routing method
      call ch_rtmusk
```

[sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L81-L82) calculates the exchanges only when incoming water volume exceeds `1.e-6` m³ before direct channel rainfall. On that branch, floodplain deposition and any wetland diversion precede bank erosion and redeposition. Potential bed incision is tracked in the morphology and sediment budgets.

```fortran
      !! calculate channel sed and nutrient processes if inflow > 0
      if (ht1%flo > 1.e-6) then
```

[sd_channel_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L275-L289) matches both names against `hydc`. The sediment–nutrient index [defaults to 1](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L132-L143) and stays there if no record name matches. [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L116) copies the selected values into the reach.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Hydraulic and sediment record names | `hydc` | [channel-lte.cha](../../../introduction-1/channels/channel-lte.cha/README.md); the [cha\_hyd](../../../introduction-1/channels/channel-lte.cha/cha_hyd.md) name selects both records |
| Geometry, bankfull discharge multiplier, sinuosity, clay content, bulk density, and bed grain size | `sd_ch(ich)` | [hyd-sed-lte.cha](../../../introduction-1/channels/hyd-sed-lte.cha/README.md) |
| Peak-flow scaling, enrichment ratios, redeposition fraction, and bed-erosion exponent | `sd_ch(ich)` | [sed\_nut.cha](../../../introduction-1/channels/sed_nut.cha/README.md) |

### Changes from SWAT 2009

SWAT 2009's default method used a simplified Bagnold transport-capacity equation to calculate net deposition or re-entrainment in the main channel. Its alternative methods added separate bank, bed, and floodplain processes. The SWAT+ degradation reach calculates floodplain trapping and fresh bank erosion ahead of water routing, with bed incision tracked separately from downstream transport.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:2.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Bagnold, R.A. 1977. Bed load transport by natural rivers. Water Resources Res. 13(2):303-312. [DOI](https://doi.org/10.1029/WR013i002p00303).
