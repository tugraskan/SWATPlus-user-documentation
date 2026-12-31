# Floodplain Exchange

When water rises above the channel banks, it can spread over the floodplain, divert water into linked wetlands, and remain detained above bankfull after routing. Water diverted into a linked wetland enters that wetland's own storage balance, whereas water detained in the reach's floodplain compartment stays inside the reach boundary for subsequent routing steps. Associated floodplain sediment and particulate-nutrient trapping is described in [Overbank Flow and Floodplain Deposition](../sediment-routing/overbank-flow-and-floodplain-deposition.md).

### Overbank water and wetland filling

The overbank flow fraction rises smoothly with estimated peak discharge relative to an adjusted bankfull discharge, reaching $0.4$ at adjusted bankfull flow and approaching $0.8$ at large flood peaks:

$$
f_{\text{ob}} = 0.8\,\frac{Q_{\text{peak}}^3}{Q_{\text{peak}}^3 + Q_{\text{bf}}^3} \qquad \text{7:1.1.12}
$$

where:

- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $Q_{\text{peak}}$ is the [estimated daily peak inflow rate](flow-rate-and-velocity.md) (m³/s).
- $Q_{\text{bf}}$ is the rating-curve bankfull discharge scaled by a dimensionless multiplier (m³/s).

SWAT+ activates overbank exchange and wetland filling only when $f_{\text{ob}} > 0.05$, which corresponds to a peak above about $0.41$ times the adjusted bankfull discharge, so exchange can begin below that discharge. On those days, the overbank water volume is drawn from the daily inflow including direct channel rainfall:

$$
V_{\text{ob}} = f_{\text{ob}} V_{\text{in}} \qquad \text{7:1.1.13}
$$

where:

- $V_{\text{ob}}$ is the daily overbank water volume available for exchange (m³).
- $f_{\text{ob}}$ is the dimensionless overbank fraction.
- $V_{\text{in}}$ is daily reach inflow including direct channel rain (m³).

From that overbank volume, SWAT+ fills linked floodplain wetlands sequentially up to each wetland's emergency storage volume, limited by the available deficit and the remaining overbank water. Each diverted fraction carries the proportional share of remaining sediment and nutrients; undiverted water stays in the reach for routing.

### Floodplain storage after routing

At the end of each routing substep, the main channel retains water up to its bankfull storage volume. When the remaining storage is larger than that, the excess stays in the floodplain compartment; otherwise the floodplain holds none.

$$
V_{\text{fp}} = V_{\text{rem}} - V_{\text{bf}} \qquad \text{7:1.1.14}
$$

where:

- $V_{\text{fp}}$ is floodplain storage (m³).
- $V_{\text{rem}}$ is the combined reach storage left after the substep's outflow (m³).
- $V_{\text{bf}}$ is the bankfull channel storage volume (m³).

Above bankfull, the rating curve extends channel geometry using a floodplain side slope and floodplain roughness (see [Channel Characteristics](channel-characteristics.md)). Floodplain water rejoins combined storage on the next routing step, including across days.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Overbank fraction and volume | 7:1.1.12, 7:1.1.13 | Direct, limited to the range 0–1 and applied when the fraction exceeds 0.05. |
| Floodplain storage after routing | 7:1.1.14 | Direct split of storage at the bankfull volume. |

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

Floodplain sediment and particulate-nutrient trapping (`trap_eff`, `fp_dep`) are evaluated immediately inside this branch before wetland filling ([Overbank Flow and Floodplain Deposition](../sediment-routing/overbank-flow-and-floodplain-deposition.md)).

**Wetland filling.** [proc_cha.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_cha.f90#L40-L45), [overbank_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/overbank_read.f90#L27-L74), and [sd_channel_surf_link.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L17-L68) expand linked surface objects into HRU lists. Each wetland's emergency storage `wet_ob(iihru)%evol` is set at initialization ([wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L129-L145)). The routine then fills linked wetlands sequentially up to that volume.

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

**Gridded groundwater.** With the [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md) switch set to `1`, overbank days also call a [floodplain exchange with the aquifer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L165-L168). It [changes channel storage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_floodplain.f90#L77-L103).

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_{\text{ob}}$ | `fr_ob` | Built-in cubic curve with a `0.8` ceiling |
| $Q_{\text{peak}}$ | `peakrate` | Calculated from inflow before rain, [pk_rto](../../../introduction-1/channels/sed_nut.cha/pk_rto.md), and drainage area (m³/s) |
| $Q_{\text{bf}}$ | `bf_flow` | Bankfull rating-curve flow times [bankfull_flo](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) in `hyd-sed-lte.cha`; 0 if the entry is 1.e-6 or less |
| $V_{\text{in}}$ | `ht1%flo` | Daily inflow including direct channel rain (m³) |
| $V_{\text{ob}}$ | `flovol_ob` | `fr_ob * ht1%flo` (m³) |
| $V_{\text{rem}}$ | `tot_stor(jrch)%flo` | Storage left after outflow (m³) |
| $V_{\text{bf}}$ | `ch_rcurv(jrch)%elev(2)%vol_ch` | Rating-curve bankfull volume ([Channel Characteristics](channel-characteristics.md)) |
| $V_{\text{fp}}$ | `fp_stor(jrch)%flo` | Calculated (m³) |

Wetland HRUs are linked to reaches in [chan-surf.lin](../../../introduction-1/connectivity/chan_surf.lin.md). Each wetland's emergency volume is its HRU area times the emergency depth [dp_es](../../../introduction-1/wetlands/hydrology.wet/dp_es.md), and with a weir row it is raised to at least 1.2 times the weir storage.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **Zero bankfull flow:** [`sd_hydsed_init.f90#L97-L98`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L97-L98) can set the bankfull flow factor to zero, and [`sd_channel_sediment3.f90#L111`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L111) divides by the resulting bankfull flow before that estimate is replaced; with a positive peak the fraction is then 0.8 (from source reading).
* **Wetland filling changes the allowance for later wetlands:** [`sd_channel_sediment3.f90#L181-L205`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L181-L205) subtracts the fill from the overbank volume before checking that it is a wetland with a positive fill, so an overfull wetland increases the volume for later ones and other units use up allowance (from source reading).
* **Routing units are read as HRU numbers:** Linked routing units are expanded using element numbers as HRU numbers ([`ru_read_elements.f90#L131-L147`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_read_elements.f90#L131-L147)) (from source reading).
* **Gridded floodplain exchange is overwritten:** The floodplain exchange with the aquifer in [`gwflow_floodplain.f90#L77-L103`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_floodplain.f90#L77-L103) changes channel storage, which routing then rebuilds while the reach holds water (from source reading).

</details>

### Changes from SWAT 2009

- The floodplain cross section uses the input side slope and roughness, without the flat benches of SWAT 2009.
- A share of each day's inflow, based on the peak rate, can fill linked wetlands before routing.
- Water above bankfull after routing is held as floodplain storage and routed again.

### Related literature

- Barresi Armoa, O. L., J. G. Arnold, K. Bieger, S. Sauvage, and J. M. Sánchez-Pérez. (2024). Large wetlands representation in SWAT+: The case of the Pantanal in the Paraguay River Basin. *Frontiers in Water* 1451648. [DOI](https://doi.org/10.3389/frwa.2024.1451648)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:1.1, equations 7:1.1.8–7:1.1.10, pp. 429–430. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=458)
