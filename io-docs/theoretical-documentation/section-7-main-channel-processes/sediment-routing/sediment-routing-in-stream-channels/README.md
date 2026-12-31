# Sediment Routing in Stream Channels

A reach receives sediment with the water arriving from upstream reaches and other connected sources. During overbank flow, some of that sediment settles on the floodplain, and some of the remaining load can be carried into connected wetlands. Bank erosion then supplies fresh sediment, part of which settles in the channel. These exchanges act on the day's incoming load before it enters reach storage.

### Daily suspended sediment budget

Over a day, the suspended sediment stored in the channel and floodplain water changes by:

- the incoming load,
- less floodplain deposition and the sediment carried into connected wetlands,
- plus bank erosion, less the fresh bank material deposited again,
- less the sediment routed downstream and removed with transmission seepage.

When overbank water fills a connected wetland, the water transferred carries the same fraction of the suspended load remaining after floodplain deposition. The transfer is limited by the wetland's available storage up to its emergency volume and by the overbank water available. [Overbank Flow and Floodplain Deposition](../overbank-flow-and-floodplain-deposition.md), [Bank Erosion and Channel Deposition](../bank-erosion-and-channel-deposition.md), and [Potential Bed Incision](../potential-bed-incision.md) describe the reach exchange processes and bed diagnostics.

### Downstream export and seepage

At each water-routing step, the incoming water and sediment mix with what is already in the reach. The downstream outflow takes the same fraction of the sediment as of the water:

$$
M_{\text{out},i} = M_{\text{mix}} \frac{V_{\text{out},i}}{V_{\text{mix}}} \qquad \text{7:2.2.12}
$$

where:

- $M_{\text{out},i}$ is the sediment exported in routing step $i$ (t).
- $M_{\text{mix}}$ is the mixed sediment mass immediately before outflow (t).
- $V_{\text{out},i}$ is the outflow volume in that step (m³).
- $V_{\text{mix}}$ is the mixed water volume before outflow (m³).

After each outflow, the water and suspended sediment left in the reach are divided between the channel and the floodplain at the bankfull volume. After the last routing step of the day, [transmission seepage](../../water-routing/transmission-losses.md) removes the same fraction of the **channel** sediment as of the channel water:

$$
M_{\text{seep}} = M_{\text{ch}} \frac{V_{\text{seep}}}{V_{\text{ch}}} \qquad \text{7:2.2.13}
$$

where:

- $M_{\text{seep}}$ is the sediment removed with seepage (t).
- $M_{\text{ch}}$ is the suspended sediment in the channel before seepage (t).
- $V_{\text{seep}}$ is the seepage volume (m³).
- $V_{\text{ch}}$ is the channel water volume before seepage (m³).

Evaporation removes water but not sediment, so it raises the concentration of the sediment left in the channel. Suspended sediment held in water above bankfull stays in storage and is available for routing on later days.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Proportional outflow | 7:2.2.12 | Direct at each routing step. Same ratio as SWAT 2009 equation 7:2.2.35. |
| Transmission seepage | 7:2.2.13 | Direct, once per day after routing. |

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

**Proportional outflow — direct.** The water outflow comes from the [Muskingum](../../water-routing/muskingum-routing-method.md) or [variable storage](../../water-routing/variable-storage-routing-method.md) method ([ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L156)). [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L163-L169) then applies the outflow ratio to the whole mixed storage and adds the result to the outflow hydrograph:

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $M_{\text{mix}}$, $V_{\text{mix}}$ | `tot_stor(jrch)%sed`, `tot_stor(jrch)%flo` | Calculated at each routing step |
| $V_{\text{out},i}$ | `outflo` | Routing method set by [rte_cha](../../../../introduction-1/basin-1/codes.bsn/rte_cha.md) in `codes.bsn` |
| $M_{\text{out},i}$ | `rto * tot_stor(jrch)%sed` | Added to `ht2%sed` |
| $M_{\text{ch}}$, $V_{\text{ch}}$ | `ch_stor(jrch)%sed`, `ch_stor(jrch)%flo` | Calculated |
| $V_{\text{seep}}$ | `trans_loss` | [Transmission Losses](../../water-routing/transmission-losses.md) |
| $M_{\text{seep}}$ | Sediment removed by scaling `ch_stor(jrch)` | Calculated |

The redeposited share of bank material is set by [wash_bed_fr](../../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) in `sed_nut.cha`.

### Changes from SWAT 2009

- The load is adjusted for floodplain deposition, wetland diversion, bank erosion, and redeposition before it is routed.
- The outflow takes the same share of the mixed storage as of the water at each routing step.
- There is no transport capacity limit on the sediment.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:2.2, equations 7:2.2.7 (p. 449) and 7:2.2.35 (p. 458). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=486)
