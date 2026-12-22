# Floodplain Exchange

When water rises above the channel banks, it can spread over the floodplain, divert water into linked wetlands, and remain detained above bankfull after routing. Water diverted into a linked wetland enters that wetland's own storage balance, whereas water detained in the reach's floodplain compartment stays inside the reach boundary for subsequent routing steps. Associated floodplain sediment and particulate-nutrient trapping is described in [Overbank Flow and Floodplain Deposition](../sediment-routing/overbank-flow-and-floodplain-deposition.md).

### Overbank water and wetland filling

The overbank flow fraction rises smoothly with estimated peak discharge relative to an adjusted bankfull discharge, reaching $0.4$ at adjusted bankfull flow and approaching $0.8$ at large flood peaks:

$$
f_{\text{ob}} = 0.8\,\frac{Q_{\text{peak}}^3}{Q_{\text{peak}}^3 + Q_{\text{bf}}^3} \qquad \text{7:1.8.1}
$$

where:

- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $Q_{\text{peak}}$ is the [estimated daily peak inflow rate](flow-rate-and-velocity.md) ($\text{m}^3/\text{s}$).
- $Q_{\text{bf}}$ is the rating-curve bankfull discharge scaled by a dimensionless multiplier ($\text{m}^3/\text{s}$).

SWAT+ activates overbank exchange and wetland filling only when $f_{\text{ob}} > 0.05$, which corresponds to a peak above about $0.41$ times the adjusted bankfull discharge, so exchange can begin below that discharge. On those days, the overbank water volume is drawn from the daily inflow including direct channel rainfall:

$$
V_{\text{ob}} = f_{\text{ob}} V_{\text{in}} \qquad \text{7:1.8.2}
$$

where:

- $V_{\text{ob}}$ is the daily overbank water volume available for exchange ($\text{m}^3$).
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $V_{\text{in}}$ is daily reach inflow including direct channel rain ($\text{m}^3$).

From that overbank volume, SWAT+ fills linked floodplain wetlands sequentially up to each wetland's emergency storage volume, limited by the available deficit and the remaining overbank water. Each diverted fraction carries the proportional share of remaining sediment and nutrients; undiverted water stays in the reach for routing.

### Floodplain storage after routing

At the end of each routing substep, the main channel retains water up to its bankfull storage volume. Any water above that volume stays in the floodplain compartment:

$$
V_{\text{fp}} = V_{\text{rem}} - V_{\text{bf}} \qquad \text{7:1.8.3}
$$

where:

- $V_{\text{fp}}$ is floodplain storage ($\text{m}^3$).
- $V_{\text{rem}}$ is the combined reach storage left after the substep's outflow ($\text{m}^3$).
- $V_{\text{bf}}$ is the bankfull channel storage volume ($\text{m}^3$).

Above bankfull, the rating curve extends channel geometry using a floodplain side slope and floodplain roughness (see [Channel Characteristics](channel-characteristics.md)). Floodplain water rejoins combined storage on the next routing step, including across days.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:1.8.1 Overbank fraction | $f_{\text{ob}} = 0.8\,\frac{Q_{\text{peak}}^3}{Q_{\text{peak}}^3 + Q_{\text{bf}}^3}$ | **SWAT+ addition**. Limited to 0–1 and active above 0.05. It overwrites two preliminary estimates. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L131-L138) |
| 7:1.8.2 Overbank volume | $V_{\text{ob}} = f_{\text{ob}} V_{\text{in}}$ | **SWAT+ addition**. Uses the inflow after direct rainfall is added. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L131-L138) |
| 7:1.8.3 Floodplain storage | $V_{\text{fp}} = V_{\text{rem}} - V_{\text{bf}}$ | **SWAT+ addition**. Storage after each routing step is divided at the bankfull volume. [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186) |
| Wetland filling | Not an equation | **SWAT+ addition**. Water is transferred in order up to the emergency storage volume of each linked wetland. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) |
| Gridded groundwater floodplain exchange | Not an equation | **SWAT+ addition**. Active only with gridded groundwater on overbank days. Routing overwrites the change in channel storage. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L165-L168) |

**Overbank fraction and volume — direct, overwriting preliminary estimates.** [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L131-L138) replaces the preliminary logistic and ratio estimates of `flovol_ob` and `fr_ob` ([lines 109–122](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L109-L122)) with the bounded cubic expression and activates overbank exchange whenever `fr_ob > 0.05`:

```fortran
      q_coef = 0.8
      fr_ob = q_coef * (peakrate ** 3. / (peakrate ** 3. + bf_flow ** 3.))
        fr_ob = Min (1., fr_ob)
        fr_ob = Max (0., fr_ob)

      !if (flovol_ob < 0.05 * ht1%flo) flovol_ob = 0.
      if (fr_ob > 0.05) then
        flovol_ob = fr_ob * ht1%flo
```

Because [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L97-L98) sets `bankfull_flo = 0.` when `<= 1.e-6`, `bf_flow` can be zero (a division-by-zero hazard in the overwritten `peakrate / bf_flow` line at [line 111](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L111)). With a zero `bf_flow` and a positive peak rate, the cubic expression gives its maximum of 0.8. Floodplain sediment and particulate-nutrient trapping (`trap_eff`, `fp_dep`) are evaluated immediately inside this branch before wetland filling ([Overbank Flow and Floodplain Deposition](../sediment-routing/overbank-flow-and-floodplain-deposition.md)).

**Wetland filling — direct.** [proc_cha.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_cha.f90#L40-L45), [overbank_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/overbank_read.f90#L27-L74), and [sd_channel_surf_link.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L17-L68) expand linked surface objects into HRU lists (noting that `ru` entries index `ru_elem` element IDs as HRU numbers per [ru_read_elements.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_read_elements.f90#L131-L147)). Each wetland's emergency storage `wet_ob(iihru)%evol` is set at initialization ([wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L129-L145)). The routine then fills linked wetlands sequentially up to that volume.

[sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205)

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

Because `flovol_ob = flovol_ob - wet_fill` executes before checking `ires > 0` or `wet_fill > 0.`, an already overfilled wetland (`wet_fill < 0`) increases `flovol_ob` for later recipients, a non-wetland HRU consumes allowance, and a full capture (`rto = 1.`) leaves `ht1%flo = 0.` for remaining iterations.

**Gridded groundwater floodplain exchange — optional.** When `bsn_cc%gwflow == 1` on overbank days, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L165-L168) calls [gwflow_floodplain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_floodplain.f90#L77-L82) to exchange water across connected floodplain cells:

```fortran
            Q = 0.
            if(gw_state(cell_id)%head > chan_stage) then
              Q = bed_K * flow_area * (-1) !gw discharge (negative Q: leaving aquifer)
            else
              Q = bed_K * flow_area !seepage (positive Q: entering aquifer)
            endif
```

The routine adds `-Q` to `ch_stor(chan_id)%flo` at [line 98](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_floodplain.f90#L98), though routing afterward rewrites `ch_stor` from `tot_stor` ([Channel Water Balance](channel-water-balance.md)).

**Floodplain storage after routing — direct.** After each routing step's release, [ch_rtmusk.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186) partitions the remaining reach volume at `ch_rcurv(jrch)%elev(2)%vol_ch`:

```fortran
          if (tot_stor(jrch)%flo > ch_rcurv(jrch)%elev(2)%vol_ch) then
            !! fill channel to bank full if below
            rto = (tot_stor(jrch)%flo - ch_rcurv(jrch)%elev(2)%vol_ch) / tot_stor(jrch)%flo
            fp_stor(jrch) = rto * tot_stor(jrch)
            ch_stor(jrch) = (1. - rto) * tot_stor(jrch)
          else
            ch_stor(jrch) = tot_stor(jrch)
            fp_stor(jrch) = hz
          end if

          tot_stor(jrch) = ch_stor(jrch) + fp_stor(jrch)
```

Transmission seepage and evaporation then act only on `ch_stor`, while the combined `tot_stor` carries `fp_stor` forward to the next step; overbank rating-curve geometry (`fps`, `fpn`, `1.2` and `2.0` bankfull points) is detailed in [Channel Characteristics](channel-characteristics.md).

Inputs and state used on this page:

- Wetland recipients & emergency volume: `sd_ch(ich)%fp%hru`, `wet_ob(iihru)%evol`. [chan-surf.lin](../../../introduction-1/connectivity/chan_surf.lin.md); emergency depth [dp_es](../../../introduction-1/wetlands/hydrology.wet/dp_es.md) × HRU area (m³); with a weir row, raised to at least 1.2 × the weir storage
- Floodplain groundwater switch: `bsn_cc%gwflow`. [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md)
- Floodplain slope and roughness: `sd_ch(i)%fps`, `sd_ch(i)%fpn`. [fps](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) and [fpn](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) in the overbank rating curve
- Thresholds: `0.8`, `0.05`, `1.e-6`. Built-in constants

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Overbank fraction $f_{\text{ob}}$ | `fr_ob` | Built-in cubic curve (`0.8` ceiling, `[0, 1]` bounds); active above `0.05` |
| Peak inflow $Q_{\text{peak}}$ | `peakrate` | Calculated from pre-rain inflow, [pk_rto](../../../introduction-1/channels/sed_nut.cha/pk_rto.md), and drainage area (m³/s) |
| Effective bankfull discharge $Q_{\text{bf}}$ | `bf_flow` | Bankfull rating-curve flow × [bankfull_flo](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) (`0.` if $\le 10^{-6}$) |
| Reach inflow $V_{\text{in}}$ | `ht1%flo` | Daily inflow including direct channel rain (m³) |
| Overbank volume $V_{\text{ob}}$ | `flovol_ob` | `fr_ob * ht1%flo` using rain-inclusive inflow (m³) |
| Bankfull storage $V_{\text{bf}}$ and remainder $V_{\text{rem}}$ | `ch_rcurv(jrch)%elev(2)%vol_ch`, `tot_stor(jrch)%flo` | Rating-curve bankfull volume ([Channel Characteristics](channel-characteristics.md)) and post-outflow storage (m³) |
| Floodplain storage $V_{\text{fp}}$ | `fp_stor(jrch)%flo` | Combined storage exceeding bankfull volume (m³) |

### Changes from SWAT 2009

SWAT 2009 represented overbank flow using a fixed compound cross section and floodplain benches (). SWAT+ routes overbank rating points using `fps` and `fpn`, uses a peak-driven cubic overbank fraction to fill linked floodplain wetlands before routing, and retains post-routing water above bankfull in `fp_stor`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:1.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Barresi Armoa, O.L., J.G. Arnold, K. Bieger, S. Sauvage, and J.M. Sánchez-Pérez. 2024. Large wetlands representation in SWAT+: The case of the Pantanal in the Paraguay River Basin. _Frontiers in Water_ 1451648. [DOI](https://doi.org/10.3389/frwa.2024.1451648).
