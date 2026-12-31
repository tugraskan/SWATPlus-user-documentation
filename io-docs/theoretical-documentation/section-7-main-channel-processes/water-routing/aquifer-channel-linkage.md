# Aquifer-Channel Linkage

Groundwater can sustain streamflow between storms. A lumped aquifer represents this contribution as baseflow released from a single water store. A gridded aquifer resolves groundwater head along a reach, so one part of the reach can gain water while another loses it.

### Baseflow from a lumped aquifer

Daily baseflow depth $B$ (mm) from a lumped aquifer is governed by aquifer storage, daily recharge, the baseflow recession constant, and the water-table discharge threshold, as described in [Groundwater Baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md). A millimeter of baseflow over one hectare supplies 10 cubic meters of water, which is delivered to connected reaches either through direct object connections or through the geomorphic network allocation below.

One linkage method allows more of the channel network to receive baseflow on wetter days. It estimates the length of network that can receive discharge from the ratio of daily baseflow to a reference baseflow.

$$
L_{\text{target}}=L_{\text{net}}\frac{B}{B_{\text{ref}}} \qquad \text{7:1.7.1}
$$

where:

- $L_{\text{target}}$ is the target contributing length (km).
- $L_{\text{net}}$ is total linked channel length (km).
- $B$ is today's aquifer baseflow depth (mm).
- $B_{\text{ref}}$ is the reference daily baseflow depth (mm).

The procedure ranks reaches by drainage area. It starts with the smallest drainage area whose remaining length in the ranking fits within the target, then includes that whole reach and all later reaches in the ranking. Each selected reach receives a share of the aquifer hydrograph proportional to its length among selected reaches. The reference discharge sets the scale for network expansion. Daily aquifer discharge can exceed it. The receiving reach adds its share of water and transported mass to the incoming hydrograph before routing.

### Exchange with a gridded aquifer

A stream gains water where groundwater head exceeds the stream surface elevation. It loses water where groundwater head is lower. The bed limits exchange, so a thicker or less permeable bed passes less water for the same difference in head. Where the water table is below the bed, the water depth drives stream leakage. SWAT+ takes this depth as the bankfull depth, or as a zone depth supplied by the user, not the depth of the water routed that day.

$$
Q_{\text{bed}}=K_{\text{bed}} A_{\text{bed}}\frac{\Delta H}{b_{\text{bed}}} \qquad \text{7:1.7.2}
$$

where:

- $Q_{\text{bed}}$ is the potential signed exchange rate (cubic meters per day, positive into groundwater).
- $K_{\text{bed}}$ is bed hydraulic conductivity (meters per day).
- $A_{\text{bed}}$ is the contact area (square meters).
- $\Delta H$ is the signed driving head (meters).
- $b_{\text{bed}}$ is bed thickness (meters).

The contact area is reach width times the length of stream in the cell. The daily calculation limits transfer to water available on the supplying side. Canal seepage provides a separate exchange path. Tile drains deliver groundwater to streams when the water table rises above drain elevation, and groundwater above the land surface can enter a connected reach as saturation-excess flow.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Contributing length and reach allocation | 7:1.7.1 | Direct, for reaches listed in `aqu_cha.lin`. |
| Streambed exchange | 7:1.7.2 | Direct, when gridded groundwater is on; see known implementation issues below. |

**Lumped-aquifer dispatch and object connections — direct.** [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L300-L303) dispatches 1D aquifers to [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L110-L120), which computes daily baseflow depth $B$ and converts it to cubic meters over the aquifer area (see [Groundwater Baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md)). Ordinary object connections transfer the specified fraction of a donor hydrograph to the receiver in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L184-L211).

**Geomorphic reach allocation — direct.** [`aqu2d_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_read.f90#L28-L70) reads `aqu_cha.lin`, and [`aqu2d_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_init.f90#L23-L78) assigns reach pointers, sorts channel records by drainage area, and computes remaining lengths. When `db_mx%aqu2d > 0`, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L282-L304) computes `contrib_len`, sets channel fractions, and saves the aquifer hydrograph:

```fortran
      if (db_mx%aqu2d > 0) then
        contrib_len = aq_ch(iaq)%len_tot * aqu_d(iaq)%flo / aqu_dat(iaq)%bf_max

        !! find the first channel contributing
        icontrib = 0
        do icha = 1, aq_ch(iaq)%num_tot
          if (contrib_len >= aq_ch(iaq)%ch(icha)%len_left) then
            icontrib = icha
            contrib_len_left = aq_ch(iaq)%ch(icha)%len_left + aq_ch(iaq)%ch(icha)%len
            exit
          end if
        end do
        !! set fractions for flow to each channel
        do icha = 1, aq_ch(iaq)%num_tot
          if (icha >= icontrib .and. icontrib > 0) then
            aq_ch(iaq)%ch(icha)%flo_fr = aq_ch(iaq)%ch(icha)%len / contrib_len_left
          else
            aq_ch(iaq)%ch(icha)%flo_fr = 0.
          end if
        end do
        !! save hydrographs to distribute on following day
        aq_ch(iaq)%hd = ob(icmd)%hd(1)
      end if
```

Before channel sediment and flow routing, [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L118-L143) adds each linked reach's share of water, salt, and constituent mass to `ht1` and `hcs1` and clears `flo_fr`:

```fortran
      if (sd_ch(ich)%aqu_link > 0) then
        iaq = sd_ch(ich)%aqu_link
        iaq_ch = sd_ch(ich)%aqu_link_ch
        if (aq_ch(iaq)%ch(iaq_ch)%flo_fr > 0.) then
          chsd_d(ich)%aqu_in = (aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd%flo) / 86400.
          chsd_d(ich)%aqu_in_mm = (aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd%flo) / (10. * ob(icmd)%area_ha)
          !! add aquifer flow to inflow
          aqu_inflo = aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd%flo
          rto = aqu_inflo / ht1%flo
          ob(icmd)%tsin(:) = (1. + rto) * ob(icmd)%tsin(:)
          ht1 = ht1 + aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_ch(iaq)%hd
          !rtb salt
          do isalt=1,cs_db%num_salts
            gw_salt_in = aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_chcs(iaq)%hd(1)%salt(isalt) !kg
            chsalt_d(ich)%salt(isalt)%gw_in = gw_salt_in !kg
            hcs1%salt(isalt) = hcs1%salt(isalt) + gw_salt_in !kg
          end do
          !rtb cs
          do ics=1,cs_db%num_cs
            gw_cs_in = aq_ch(iaq)%ch(iaq_ch)%flo_fr * aq_chcs(iaq)%hd(1)%cs(ics) !kg
            chcs_d(ich)%cs(ics)%gw_in = gw_cs_in !kg
            hcs1%cs(ics) = hcs1%cs(ics) + gw_cs_in !kg
          end do
          aq_ch(iaq)%ch(iaq_ch)%flo_fr = 0.
        end if
      end if
```

**Gridded groundwater exchange — optional (`gwflow == 1`).** [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L146-L151) invokes the gridded exchange routines after linked-aquifer addition and before routing. Across each active connected cell, [`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_channel_exch.f90#L76-L87) computes Darcy streambed exchange (`Q > 0` into groundwater, `Q < 0` into the channel; zero when `gw_head` equals `bed_elev` or `chan_stage`):

```fortran
          gw_head = gw_state(cell_id)%head
          Q = 0.
          if(gw_head < bed_elev) then
            head_diff = chan_depth
            Q =  bed_K * (head_diff / bed_thick) * flow_area !stream leakage (positive Q: entering aquifer)
          elseif (gw_head > chan_stage) then
            head_diff = gw_head - chan_stage
            Q = bed_K * (head_diff / bed_thick) * flow_area * (-1) !gw discharge (negative Q: leaving aquifer)
          elseif (gw_head > bed_elev .and. gw_head < chan_stage) then
            head_diff = chan_stage - gw_head
            Q = bed_K * (head_diff / bed_thick) * flow_area !stream leakage (positive Q: entering aquifer)
          endif
```

[`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_channel_exch.f90#L90-L111) caps exchange by supplying storage, updates cell storage and head, and applies `-Q` to `ch_stor(chan_id)%flo`. [`gwflow_canal.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_canal.f90#L89-L90) is also called for each reach, but its channel-linked canal loop does not execute: [`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_read.f90#L1315-L1324) allocates empty canal lists and nothing sets the canal count above zero, so this call removes no water from the reach. External and diversion canals are handled by separate routines called from [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_simulate.f90#L188) and [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_simulate.f90#L210). When enabled, [`gwflow_tile.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_tile.f90#L29-L64) adds tile drainage above drain elevation to `ch_stor`, and [`gwflow_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_satexcess.f90#L35-L60) adds saturation-excess groundwater above ground elevation to `ch_stor`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $B$ | `aqu_d(iaq)%flo` | Computed in [Groundwater Baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md) (mm) |
| $L_{\text{target}}$ | `contrib_len` | Calculated (km) |
| $L_{\text{net}}$ | `aq_ch(iaq)%len_tot` | Sum of reach lengths in [aqu_cha.lin](../../../introduction-1/connectivity/aqu_cha.lin.md) (km) |
| $B_{\text{ref}}$ | `aqu_dat(iaq)%bf_max` | [flo_max](../../../introduction-1/aquifers/aquifer.aqu/flo_max.md) in `aquifer.aqu` (mm) |
| $Q_{\text{bed}}$ | `Q` | Calculated (m³/d) |
| $K_{\text{bed}}$, $b_{\text{bed}}$ | `gw_chan_info(chan_id)%hydc(k)`, `%thck(k)` | [chancell.gw](../../../introduction-1/gwflow/chancell.gw/README.md) (m/d, m) |
| $A_{\text{bed}}$ | `chan_width * chan_length` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) times [chan_length](../../../introduction-1/gwflow/chancell.gw/chan_length.md) (m²) |
| $\Delta H$ | `head_diff` | From cell head, [bed_elev](../../../introduction-1/gwflow/chancell.gw/bed_elev.md) less the calibration offset, and water depth: [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) or [chan_depth.gw](../../../introduction-1/gwflow/chan_depth.gw/README.md) (m) |

Gridded exchange is turned on by [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md) `= 1`. The [canal](../../../introduction-1/gwflow/codes.gw/canal.md), [tile](../../../introduction-1/gwflow/codes.gw/tile.md), and [saturation-excess](../../../introduction-1/gwflow/codes.gw/satx.md) settings in [codes.gw](../../../introduction-1/gwflow/codes.gw/README.md) select the other exchange paths.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (6)</summary>

* **Reach can take another reach's share:** [`aqu2d_init.f90#L30-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_init.f90#L30-L69) sets each reach's pointer before sorting the reach list by drainage area, so a reach can pick up another reach's fraction when file order differs from area order (from source reading).
* **Channel records are indexed by object position:** The same setup reads the channel hydraulic table with the object's position instead of the record named for the channel, unlike [`sd_hydsed_init.f90#L68-L83`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83) (from source reading).
* **No zero guard on the reference baseflow:** [`aqu_1d_control.f90#L283`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L283) divides by `bf_max` without checking for zero (from source reading).
* **No guard for zero channel inflow:** [`sd_channel_control3.f90#L118-L128`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L118-L128) divides the aquifer inflow by the channel inflow volume, which can be zero (from source reading).
* **Linked aquifer salt and constituent loads are lost:** [`sd_channel_control3.f90#L160-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L160-L162) overwrites the added loads with the incoming hydrograph before routing (from source reading).
* **Gridded exchange is overwritten:** [`ch_rtmusk.f90#L175-L186`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L175-L186) rebuilds channel storage from the combined storage, so the gridded groundwater change is discarded while the reach holds water. Conventional transmission loss is still deducted, and the recharge hydrograph assignment is commented out at [`sd_channel_control3.f90#L494-L498`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L494-L498) (from source reading).

</details>

### Changes from SWAT 2009

- Aquifers are separate objects that can supply reaches through configured connections, not only the main channel of their subbasin.
- Baseflow can be spread over a linked channel network that lengthens on wetter days.
- A gridded groundwater option adds head-driven exchange at individual stream cells.

### Related literature

- Arnold, J. G., P. M. Allen, and G. Bernhardt. (1993). A comprehensive surface-groundwater flow model. *Journal of Hydrology* 142:47–69.
- Bailey, R. T., K. Bieger, J. G. Arnold, and D. D. Bosch. (2020). A new physically-based spatially-distributed groundwater flow module for SWAT+. *Hydrology* 7(4):75. [DOI](https://doi.org/10.3390/hydrology7040075)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 2:4.2.3, p. 173. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=196)
