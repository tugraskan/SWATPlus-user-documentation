# Sediment Routing

Sediment entering a reach can leave in downstream flow, remain suspended in stored water, or settle on the floodplain. The channel itself can supply sediment when flow erodes its banks. Some of the fresh bank material settles within the reach, reducing the amount available for downstream transport. Connected wetlands can receive part of the remaining suspended load with overbank water.

The daily calculation estimates the flood peak from incoming water and uses a rating curve to relate discharge to flow velocity. It evaluates deposition and erosion before routing the remaining suspended load with the water. Potential bed incision is tracked separately from the suspended sediment budget.

- [Sediment Routing in Stream Channels](sediment-routing-in-stream-channels/README.md) describes the suspended sediment budget, wetland diversion, and the mass carried by outflow and seepage.
- [Bank, Bed Erosion, and Floodplain Deposition](bank-bed-erosion-and-floodplain-deposition.md) describes how discharge, channel dimensions, and sediment properties determine trapping, bank retreat, and potential bed incision.

### Source Code Implementation

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L374-L381) calls the controller for `chandeg` reaches longer than `1.e-3` km. Shorter reaches and reaches equal to that cutoff pass their incoming hydrograph through. [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L153-L170) records the incoming load, calls [`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L63-L298) to calculate floodplain trapping, wetland diversion, and bank and bed erosion, then calls [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L109-L201) to route the adjusted hydrograph. The sediment routine evaluates the daily exchanges only if incoming `ht1%flo > 1.e-6` m³, before adding direct channel precipitation.

| Input | How SWAT+ uses it |
| --- | --- |
| [`hyd-sed-lte.cha`](../../../introduction-1/channels/hyd-sed-lte.cha/README.md) | Supplies reach geometry, bankfull discharge multiplier, sinuosity through `wd_rto`, bank clay content, bulk density, and median bed grain size. The sediment routine overwrites the stored values from `erod_fact` and `cov_fact` before applying its bank-erosion equations. The equations leave `eq_slp` unused. |
| [`sed_nut.cha`](../../../introduction-1/channels/sed_nut.cha/README.md) | Supplies peak-flow scaling, deposition enrichment ratios, the bank deposition fraction, and the exponent for potential bed incision. The active trapping equation supersedes the one using `fp_inun_days`, and bank retreat uses the full reach length regardless of `arc_len_fr`. |

[`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L275-L289) matches both records by the hydraulic record name `hydc` in `channel-lte.cha`. [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L116) copies the selected values into the reach. The sediment?nutrient index starts at 1 and keeps that value if no name matches. [`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L132-L143)

### Changes from SWAT 2009

SWAT 2009's default method used a simplified Bagnold transport-capacity equation to calculate net deposition or re-entrainment in the main channel. Its alternative methods added separate bank, bed, and floodplain processes. The SWAT+ degradation reach calculates floodplain trapping and fresh bank erosion ahead of water routing, with bed incision tracked separately from downstream transport. [SWAT 2009 theoretical documentation, §7:2.2](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=475)

### Related literature

- Bagnold, R. A. (1977). *Bed load transport by natural rivers*. Water Resources Research, 13(2), 303–312. Background for the historical stream-power approach. [Publisher](https://doi.org/10.1029/WR013i002p00303)
