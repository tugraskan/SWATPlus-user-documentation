# Sediment Routing in Stream Channels

A reach receives sediment with the water arriving from upstream reaches and other connected sources. During overbank flow, some of that sediment settles on the floodplain, and some of the remaining load can be carried into connected wetlands. Bank erosion then supplies fresh sediment, part of which settles in the channel. These exchanges act on the day's incoming load before it enters reach storage.

### Daily suspended sediment budget

The daily mass balance combines those exchanges with downstream export and seepage, assuming the full adjusted daily load enters reach storage:

$$
\Delta M = M_{\text{in}} - M_{\text{fp}} - M_{\text{wet}} + M_{\text{bank}} - M_{\text{dep}} - M_{\text{out}} - M_{\text{seep}} \qquad \text{7:2.4.1}
$$

where:

- $\Delta M$ is the change in suspended sediment stored in the channel and floodplain water over the day (t).
- $M_{\text{in}}$ is the incoming daily sediment load before the reach exchanges (t).
- $M_{\text{fp}}$ is the sediment deposited on the floodplain (t).
- $M_{\text{wet}}$ is the sediment carried into connected wetlands (t).
- $M_{\text{bank}}$ is the sediment eroded from the banks (t).
- $M_{\text{dep}}$ is the fresh bank sediment redeposited in the channel (t).
- $M_{\text{out}}$ is the sediment routed downstream (t).
- $M_{\text{seep}}$ is the sediment removed with transmission seepage (t).

When overbank water fills a connected wetland, the water transferred carries the same fraction of the suspended load remaining after floodplain deposition. The transfer is limited by the wetland's available storage up to its emergency volume and by the overbank water available. [Overbank Flow and Floodplain Deposition](../overbank-flow-and-floodplain-deposition.md), [Bank Erosion and Channel Deposition](../bank-erosion-and-channel-deposition.md), and [Potential Bed Incision](../potential-bed-incision.md) describe the reach exchange processes and bed diagnostics.

### Downstream export and seepage

At each water-routing step, the incoming water and sediment mix with what is already in the reach. The downstream outflow takes the same fraction of the sediment as of the water:

$$
M_{\text{out},i} = M_{\text{mix}} \frac{V_{\text{out},i}}{V_{\text{mix}}} \qquad \text{7:2.4.2}
$$

where $M_{\text{out},i}$ is the sediment exported in routing step $i$ (t), $M_{\text{mix}}$ is the mixed sediment mass immediately before outflow (t), $V_{\text{out},i}$ is the outflow volume in that step (m³), and $V_{\text{mix}}$ is the mixed water volume before outflow (m³).

After each outflow, the water and suspended sediment left in the reach are divided between the channel and the floodplain at the bankfull volume. After the last routing step of the day, [transmission seepage](../../water-routing/transmission-losses.md) removes the same fraction of the **channel** sediment as of the channel water:

$$
M_{\text{seep}} = M_{\text{ch}} \frac{V_{\text{seep}}}{V_{\text{ch}}} \qquad \text{7:2.4.3}
$$

where $M_{\text{seep}}$ is the sediment removed with seepage (t), $M_{\text{ch}}$ is the suspended sediment in the channel before seepage (t), $V_{\text{seep}}$ is the seepage volume (m³), and $V_{\text{ch}}$ is the channel water volume before seepage (m³).

Evaporation removes water but not sediment, so it raises the concentration of the sediment left in the channel. Suspended sediment held in water above bankfull stays in storage and is available for routing on later days.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 7:2.4.1 Daily suspended sediment budget | Accounting summary. The code applies the exchanges to the incoming daily hydrograph in sequence, then routes the adjusted load. |
| Wetland diversion | Direct. Each linked wetland takes the fraction of the incoming hydrograph equal to its fill volume divided by the inflow volume. |
| 7:2.4.2 Proportional outflow | Direct at each routing step (carries over SWAT 2009 equation 7:2.2.35). |
| 7:2.4.3 Transmission seepage | Direct, once per day after routing. |

**Wetland diversion — direct.** After floodplain deposition, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) visits the wetland HRUs linked to the floodplain in order. Each takes water up to its emergency volume, limited by the overbank volume still available, and the same fraction of every constituent:

```fortran
        do ihru = 1, sd_ch(ich)%fp%hru_tot
          iihru = sd_ch(ich)%fp%hru(ihru)
          ires= hru(iihru)%dbs%surf_stor
          !! fill wetland storage to emergency volume
          wet_fill = wet_ob(iihru)%evol - wet(iihru)%flo
          !! calculate overbank volume left to fill wetland
          flovol_ob = flovol_ob - wet_fill
          if (flovol_ob < 0.) then
            wet_fill = wet_fill + flovol_ob
            flovol_ob = 0.
          end if
          if (ires > 0 .and. wet_fill > 0.) then
            rto = wet_fill / ht1%flo
            rto = Min (1., rto)
            if (rto > 1.e-6) then
              wet(iihru) = wet(iihru) + rto * ht1
              wet_in_d(iihru) = wet_in_d(iihru) + rto * ht1
              hru(iihru)%wet_obank_in = (rto * ht1%flo) / (10. * hru(iihru)%area_ha)
              rto1 = 1. - rto
              ob(icmd)%tsin(:) = rto1 * ob(icmd)%tsin(:)
              ht1 = rto1 * ht1
            end if
          end if
        end do
```

The available overbank volume is reduced before the code checks for a wetland and a positive fill, so a wetland already above its emergency volume increases the volume available to the next entry. The diversion runs only on overbank days, when the overbank fraction exceeds 0.05 ([sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137)). Bank erosion is then added and redeposited bank material removed ([sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L248-L271)); the calculated bed erosion is [not added](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L296-L298) to the load.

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

**Transmission seepage — direct.** After the routing loop, [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L202) removes seepage from channel storage. The seepage volume is the alluvium hydraulic conductivity times reach length times bankfull width; the wetted-perimeter form on the first assignment is overwritten on the next line:

```fortran
      if (ch_stor(jrch)%flo > 1.e-6) then
        !! mm/hr * km * m * 24. = m3
        trans_loss = sd_ch(jrch)%chk * sd_ch(jrch)%chl * rcurv%wet_perim * 24.
        trans_loss = sd_ch(jrch)%chk * sd_ch(jrch)%chl * sd_ch(jrch)%chw * 24.
        trans_loss = Min(trans_loss, ch_stor(jrch)%flo)
        !! subtract transmission loses from outflow
        rto = trans_loss / ch_stor(jrch)%flo
        ch_stor(jrch) = (1. - rto) * ch_stor(jrch)
      end if
```

The storage deduction happens whether or not gridded groundwater is active; with it active, only the [reported seepage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L203-L208) is set to zero. [Evaporation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L210-L224) then reduces only the channel water volume.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming load $M_{\text{in}}$ | `ht1%sed` | Incoming daily hydrograph of the channel |
| Floodplain deposition $M_{\text{fp}}$ | `fp_dep%sed` | Calculated ([Overbank Flow and Floodplain Deposition](../overbank-flow-and-floodplain-deposition.md)) |
| Wetland transfer $M_{\text{wet}}$ | `rto * ht1%sed`, added to `wet(iihru)` | Calculated for each linked wetland HRU |
| Wetland fill volume | `wet_fill` | Emergency volume `wet_ob(iihru)%evol` minus current wetland volume; the emergency volume is normally HRU area times [dp_es](../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) ([wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L133)) |
| Overbank volume available | `flovol_ob` | Overbank fraction times daily inflow |
| Bank erosion $M_{\text{bank}}$ | `bank_ero%sed` | Calculated ([Bank Erosion and Channel Deposition](../bank-erosion-and-channel-deposition.md)) |
| Redeposited bank sediment $M_{\text{dep}}$ | `ch_dep%sed` | [wash_bed_fr](../../../../introduction-1/channels/sed_nut.cha/wash_bed_fr.md) times bank erosion |
| Mixed storage $M_{\text{mix}}$, $V_{\text{mix}}$ | `tot_stor(jrch)%sed`, `tot_stor(jrch)%flo` | Calculated at each routing step |
| Step outflow $V_{\text{out},i}$ | `outflo` | Routing method set by [rte_cha](../../../../introduction-1/basin-1/codes.bsn/rte_cha.md) |
| Exported load $M_{\text{out}}$ | `ht2%sed` | Accumulated over the routing steps |
| Bankfull channel volume | `ch_rcurv(jrch)%elev(2)%vol_ch` | Rating curve ([Channel Characteristics](../../water-routing/channel-characteristics.md)) |
| Channel storage $M_{\text{ch}}$, $V_{\text{ch}}$ | `ch_stor(jrch)%sed`, `ch_stor(jrch)%flo` | Calculated |
| Seepage volume $V_{\text{seep}}$ | `trans_loss` | [k](../../../../introduction-1/channels/hyd-sed-lte.cha/k.md) (mm/h) times [len](../../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) times [wd](../../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) times 24 h |

### Changes from SWAT 2009

SWAT 2009 gives the proportional outflow relation as equation 7:2.2.35 in its physically based routing and as equation 7:2.2.7 in the simplified Bagnold method. SWAT+ first adjusts the daily incoming load for floodplain deposition, wetland diversion, bank erosion and redeposition of fresh bank material, then applies the outflow ratio to the mixed storage at each routing step.

### Related literature

The proportional outflow relation (equation 7:2.4.2) originates as equation 7:2.2.35 in section 7:2.2 of the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=486) (Neitsch et al., 2011), pp. 458–459.
