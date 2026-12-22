# Sediment Routing in Stream Channels

A reach receives sediment with the water arriving from upstream reaches and other connected sources. During overbank flow, some of that sediment settles on the floodplain, and some of the remaining load can be carried into connected wetlands. Bank erosion then supplies fresh sediment, part of which settles in the channel. These exchanges act on the day's incoming load before it enters reach storage.

### Daily suspended sediment budget

The daily mass balance combines those exchanges with downstream export and seepage, assuming the full adjusted daily load enters reach storage:

$$
\Delta M = M_{\text{in}} - M_{\text{fp}} - M_{\text{wet}} + M_{\text{bank}} - M_{\text{dep}} - M_{\text{out}} - M_{\text{seep}} \qquad \text{7:2.4.1}
$$

where:

- $\Delta M$ is the change in suspended sediment stored in the channel and floodplain water over the day (metric tons).
- $M_{\text{in}}$ is the incoming daily sediment load before the reach exchanges (metric tons).
- $M_{\text{fp}}$ is the sediment deposited on the floodplain (metric tons).
- $M_{\text{wet}}$ is the sediment carried into connected wetlands (metric tons).
- $M_{\text{bank}}$ is the sediment eroded from the banks (metric tons).
- $M_{\text{dep}}$ is the fresh bank sediment redeposited in the channel (metric tons).
- $M_{\text{out}}$ is the sediment routed downstream (metric tons).
- $M_{\text{seep}}$ is the sediment removed with transmission seepage (metric tons).

When overbank water fills a connected wetland, the water transferred carries the same fraction of the suspended load remaining after floodplain deposition. The transfer is limited by the wetland's available storage up to its emergency volume and by the overbank water available. [Overbank Flow and Floodplain Deposition](../overbank-flow-and-floodplain-deposition.md), [Bank Erosion and Channel Deposition](../bank-erosion-and-channel-deposition.md), and [Potential Bed Incision](../potential-bed-incision.md) describe the reach exchange processes and bed diagnostics.

### Downstream export and seepage

At each water-routing step, the incoming water and sediment mix with what is already in the reach. The downstream outflow takes the same fraction of the sediment as of the water:

$$
M_{\text{out},i} = M_{\text{mix}} \frac{V_{\text{out},i}}{V_{\text{mix}}} \qquad \text{7:2.4.2}
$$

where:

- $M_{\text{out},i}$ is the sediment exported in routing step $i$ (metric tons).
- $M_{\text{mix}}$ is the mixed sediment mass immediately before outflow (metric tons).
- $V_{\text{out},i}$ is the outflow volume in that step (m³).
- $V_{\text{mix}}$ is the mixed water volume before outflow (m³).

After each outflow, the water and suspended sediment left in the reach are divided between the channel and the floodplain at the bankfull volume. After the last routing step of the day, [transmission seepage](../../water-routing/transmission-losses.md) removes the same fraction of the main-channel sediment as of the channel water:

$$
M_{\text{seep}} = M_{\text{ch}} \frac{V_{\text{seep}}}{V_{\text{ch}}} \qquad \text{7:2.4.3}
$$

where:

- $M_{\text{seep}}$ is the sediment removed with transmission seepage (metric tons).
- $M_{\text{ch}}$ is the suspended sediment in the channel before seepage (metric tons).
- $V_{\text{seep}}$ is the seepage volume (m³).
- $V_{\text{ch}}$ is the channel water volume before seepage (m³).

Evaporation removes water but not sediment, so it raises the concentration of the sediment left in the channel. Suspended sediment held in water above bankfull stays in storage and is available for routing on later days.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:2.4.1 Daily suspended sediment budget | $\Delta M = M_{\text{in}} - M_{\text{fp}} - M_{\text{wet}} + M_{\text{bank}} - M_{\text{dep}} - M_{\text{out}} - M_{\text{seep}}$ | **Modified**. The exchanges are applied to the incoming daily load in sequence, and the adjusted load is then routed. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L153-L271) [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L166-L170) |
| 7:2.4.2 Proportional outflow | $M_{\text{out},i} = M_{\text{mix}} \frac{V_{\text{out},i}}{V_{\text{mix}}}$ | **Direct**. Applied at each routing step. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L163-L169) |
| 7:2.4.3 Transmission seepage | $M_{\text{seep}} = M_{\text{ch}} \frac{V_{\text{seep}}}{V_{\text{ch}}}$ | **Direct**. Applied once per day after routing. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L200-L201) |

**Exchanges before routing.** After floodplain deposition, [linked wetlands are filled](../../water-routing/floodplain-exchange.md) from the overbank water, and each diversion removes the same fraction of the remaining incoming sediment as of the incoming water. This happens only on overbank days, when the overbank fraction exceeds 0.05 ([sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137)). Bank erosion is then added and redeposited bank material removed ([sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L248-L271)); the calculated bed erosion is [not added](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L296-L298) to the load.

**Inflow mixing — direct.** At each routing step, [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L118-L123) adds the step's share of the adjusted daily hydrograph to the reach storage:

```fortran
          !! subdaily inflow
          inflo = ob(icmd)%tsin(irtstep) / sd_ch(jrch)%msk%substeps
          rto = inflo / ht1%flo
          rto = Max(0., rto)
          rto = Min(1., rto)
          tot_stor(jrch) = tot_stor(jrch) + rto * ht1
```

The step inflow always comes from the inflow time series; the daily-step assignment of the whole daily volume [just before](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L111-L116) is overwritten. Because the fraction is capped at one, the full adjusted load enters storage only when the time series adds up to the adjusted daily volume.

**Proportional outflow — direct.** The water outflow comes from the [Muskingum](../../water-routing/muskingum-routing-method.md) or [variable storage](../../water-routing/variable-storage-routing-method.md) method ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L156)). [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L163-L169) then applies equation 7:2.4.2 to the whole mixed storage and adds the result to the outflow hydrograph:

```fortran
          !! add outflow to daily hydrograph and subdaily flow
          rto = outflo / tot_stor(jrch)%flo
          rto = Min (1., rto)
          ht2 = ht2 + rto * tot_stor(jrch)
          ob(icmd)%hyd_flo(1,irtstep) = ob(icmd)%hyd_flo(1,irtstep) + outflo
          !! subtract outflow from total storage
          tot_stor(jrch) = (1. - rto) * tot_stor(jrch)
```

The remaining storage is then [divided at the bankfull channel volume](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L175-L186), with water and sediment in the same proportion.

**Transmission seepage — direct.** After the routing loop, the [transmission loss calculation](../../water-routing/transmission-losses.md) scales the whole channel storage, including its sediment, by the fraction of water remaining ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L200-L201)). The sediment deduction therefore also happens when gridded groundwater is active. [Evaporation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L210-L224) then reduces only the channel water volume.

Inputs and state used on this page:

- Bankfull volume (divides channel and floodplain storage): `ch_rcurv(jrch)%elev(2)%vol_ch`. Rating curve ([Channel Characteristics](../../water-routing/channel-characteristics.md))

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming load $M_{\text{in}}$ | `ht1%sed` | Incoming daily hydrograph of the channel |
| Floodplain deposition $M_{\text{fp}}$ | `fp_dep%sed` | Calculated ([Overbank Flow and Floodplain Deposition](../overbank-flow-and-floodplain-deposition.md)) |
| Wetland transfer $M_{\text{wet}}$ | `rto * ht1%sed`, added to `wet(iihru)` | Calculated for each linked wetland HRU |
| Bank erosion $M_{\text{bank}}$ | `bank_ero%sed` | Calculated ([Bank Erosion and Channel Deposition](../bank-erosion-and-channel-deposition.md)) |
| Redeposited bank sediment $M_{\text{dep}}$ | `ch_dep%sed` | [wash_bed_fr](../../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) times bank erosion |
| Mixed storage $M_{\text{mix}}$, $V_{\text{mix}}$ | `tot_stor(jrch)%sed`, `tot_stor(jrch)%flo` | Calculated at each routing step |
| Step outflow $V_{\text{out},i}$ | `outflo` | Routing method set by [rte_cha](../../../../introduction-1/basin-1/codes.bsn/rte_cha.md) |
| Exported load $M_{\text{out}}$ | `ht2%sed` | Accumulated over the routing steps |
| Channel storage $M_{\text{ch}}$, $V_{\text{ch}}$ | `ch_stor(jrch)%sed`, `ch_stor(jrch)%flo` | Calculated |
| Seepage volume $V_{\text{seep}}$ | `trans_loss` | Calculated ([Transmission Losses](../../water-routing/transmission-losses.md)) |
| Storage change $\Delta M$, seepage loss $M_{\text{seep}}$ (metric tons) | Changes in `tot_stor(jrch)%sed` and `ch_stor(jrch)%sed` | Result of the sequence above |
| Step export $M_{\text{out},i}$ (metric tons) | `rto * tot_stor(jrch)%sed` | Calculated at each routing step |

### Changes from SWAT 2009

SWAT 2009 gives the proportional outflow relation as equation 7:2.2.35 in its physically based routing and as equation 7:2.2.7 in the simplified Bagnold method. SWAT+ first adjusts the daily incoming load for floodplain deposition, wetland diversion, bank erosion and redeposition of fresh bank material, then applies the outflow ratio to the mixed storage at each routing step.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:2.2, Eq. 7:2.2.7 and 7:2.2.35 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
