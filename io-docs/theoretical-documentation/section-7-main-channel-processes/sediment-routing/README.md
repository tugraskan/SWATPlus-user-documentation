# Sediment Routing

Sediment entering a reach can leave in downstream flow, remain suspended in stored water, or settle on the floodplain. The channel itself can supply sediment when flow erodes its banks. Some of the fresh bank material settles within the reach, reducing the amount available for downstream transport. Connected wetlands can receive part of the remaining suspended load with overbank water.

The daily calculation estimates the flood peak from incoming water and uses a rating curve to relate discharge to flow velocity. It evaluates deposition and erosion before routing the remaining suspended load with the water. Potential bed incision is tracked separately from the suspended sediment budget.

- [Overbank Flow and Floodplain Deposition](overbank-flow-and-floodplain-deposition.md) describes peak discharge estimation, the overbank spill fraction, and exponential floodplain sediment and nutrient trapping.
- [Bank Erosion and Channel Deposition](bank-erosion-and-channel-deposition.md) describes cohesive bank retreat and local fresh-bank sediment redeposition.
- [Potential Bed Incision](potential-bed-incision.md) describes the slope and velocity thresholds used for bed-incision diagnostics.
- [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md) describes the suspended sediment budget, wetland diversion, and the mass carried by outflow and seepage.

### Source Code Implementation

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

[sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L81-L86) calculates the exchanges only when incoming water volume exceeds `1.e-6` m³ before direct channel rainfall. On that branch, floodplain deposition and any wetland diversion precede bank erosion and redeposition. Potential bed incision is tracked in the morphology and sediment budgets.

```fortran
      !! calculate channel sed and nutrient processes if inflow > 0
      if (ht1%flo > 1.e-6) then

      !! peak daily flow rate - m3/s using the Fuller and Peck (1974) equation for peak to mean flow ratio
      pk_rto = sd_ch(ich)%pk_rto * (1. + 2.66 * (ob(icmd)%area_ha / 100.) ** (-.3))
      peakrate = pk_rto * ht1%flo / 86400.     !m3/s
```

| Input record | How SWAT+ uses it |
| --- | --- |
| [channel-lte.cha](../../../introduction-1/channels/channel-lte.cha/README.md) | The [cha_hyd](../../../introduction-1/channels/channel-lte.cha/cha_hyd.md) name selects both records below. |
| [hyd-sed-lte.cha](../../../introduction-1/channels/hyd-sed-lte.cha/README.md) | Supplies geometry, the bankfull discharge multiplier, sinuosity, clay content, bulk density and median bed grain size. |
| [sed_nut.cha](../../../introduction-1/channels/sed_nut.cha/README.md) | Supplies peak-flow scaling, nutrient enrichment ratios, the fresh-bank deposition fraction and the exponent for potential bed incision. |

[sd_channel_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L275-L289) matches both names against `hydc`. The sediment–nutrient index [defaults to 1](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L132-L143) and stays there if no record name matches. [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L116) copies the selected values into the reach.

### Changes from SWAT 2009

SWAT 2009's default method used a simplified Bagnold transport-capacity equation to calculate net deposition or re-entrainment in the main channel. Its alternative methods added separate bank, bed, and floodplain processes. The SWAT+ degradation reach calculates floodplain trapping and fresh bank erosion ahead of water routing, with bed incision tracked separately from downstream transport. [SWAT 2009 theoretical documentation, §7:2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=475)

### Related literature

- Bagnold, R. A. (1977). *Bed load transport by natural rivers*. Water Resources Research, 13(2), 303–312. Background for the historical stream-power approach. [Publisher](https://doi.org/10.1029/WR013i002p00303)
