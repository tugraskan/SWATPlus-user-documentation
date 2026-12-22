# Aquifer-Channel Linkage

Groundwater can sustain streamflow between storms. A lumped aquifer represents this contribution as baseflow released from a single water store. A gridded aquifer resolves groundwater head along a reach, so one part of the reach can gain water while another loses it.

### Baseflow from a lumped aquifer

Daily baseflow depth $B$ (mm) from a lumped aquifer is governed by aquifer storage, daily recharge, the baseflow recession constant, and the water-table discharge threshold, as described in [Groundwater Baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md). A millimeter of baseflow over one hectare supplies 10 cubic meters of water, which is delivered to connected reaches either through direct object connections or through the geomorphic network allocation below.

One linkage method allows more of the channel network to receive baseflow on wetter days. It estimates the length of network that can receive discharge from the ratio of daily baseflow to a reference baseflow.

$$
L_{\text{target}}=L_{\text{net}}\frac{B}{B_{\text{ref}}} \qquad \text{7:1.9.1}
$$

where:

- $L_{\text{target}}$ is the target contributing length (km).
- $L_{\text{net}}$ is total linked channel length (km).
- $B$ is today's aquifer baseflow depth (mm).
- $B_{\text{ref}}$ is the reference daily baseflow depth (mm).

The procedure ranks reaches by drainage area. It starts with the smallest drainage area whose remaining length in the ranking fits within the target, then includes that whole reach and all later reaches in the ranking. Each selected reach receives a share of the aquifer hydrograph proportional to its length among selected reaches. The reference discharge sets the scale for network expansion. Daily aquifer discharge can exceed it. The receiving reach adds its share of water and transported mass to the incoming hydrograph before routing.

### Exchange with a gridded aquifer

A stream gains water where groundwater head exceeds the stream surface elevation. It loses water where groundwater head is lower. The bed limits exchange, so a thicker or less permeable bed passes less water for the same difference in head. Where the water table is below the bed, the model uses water depth as the driving head for stream leakage.

$$
Q_{\text{bed}}=K_{\text{bed}} A_{\text{bed}}\frac{\Delta H}{b_{\text{bed}}} \qquad \text{7:1.9.2}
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
| 7:1.9.1 Contributing channel length | $L_{\text{target}}=L_{\text{net}}\frac{B}{B_{\text{ref}}}$ | **SWAT+ addition**. Allocates baseflow across the reaches linked to an aquifer. [aqu_1d_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L282-L304) |
| 7:1.9.2 Streambed exchange | $Q_{\text{bed}}=K_{\text{bed}} A_{\text{bed}}\frac{\Delta H}{b_{\text{bed}}}$ | **SWAT+ addition**. Used only with gridded groundwater. Three cases set the driving head. [gwflow_channel_exch.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_channel_exch.f90#L76-L87) |

**Lumped-aquifer dispatch and object connections — direct.** [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L300-L303) dispatches 1D aquifers to [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L110-L120), which computes daily baseflow depth $B$ and converts it to cubic meters over the aquifer area (see [Groundwater Baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md)). Ordinary object connections transfer the specified fraction of a donor hydrograph to the receiver in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L184-L211).

**Geomorphic reach allocation — direct.** [`aqu2d_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_read.f90#L28-L70) reads `aqu_cha.lin`, and [`aqu2d_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_init.f90#L23-L78) assigns reach pointers, sorts channel records by drainage area, and computes remaining lengths. The initialization sets each reach's `aqu_link_ch` before sorting `aq_ch(iaq)%ch` and leaves that pointer unchanged, so a reach can pick up another reach's fraction if file order differs from drainage-area order; it also indexes `sd_chd` directly with `ob(iob)%props` rather than resolving through `sd_dat(idat)%hyd` as in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83). When `db_mx%aqu2d > 0`, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L282-L304) computes `contrib_len` without a zero guard on `bf_max`, sets channel fractions, and saves the aquifer hydrograph:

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

Here `rto = aqu_inflo / ht1%flo` has no guard for dry channel inflow (`ht1%flo == 0.`), and when constituents are active [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L160-L162) subsequently overwrites `hcs1` from `obcs(icmd)%hin(1)` before routing.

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

[`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_channel_exch.f90#L90-L111) caps exchange by supplying storage, updates cell storage and head, and applies `-Q` to `ch_stor(chan_id)%flo`. [`gwflow_canal.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_canal.f90#L89-L90) is also called for each reach, but its channel-linked canal loop does not execute: [`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_read.f90#L1315-L1324) allocates empty canal lists and nothing sets the canal count above zero, so this call removes no water from the reach. External and diversion canals are handled by separate routines called from [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_simulate.f90#L188) and [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_simulate.f90#L210). When enabled, [`gwflow_tile.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_tile.f90#L29-L64) adds tile drainage above drain elevation to `ch_stor`, and [`gwflow_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_satexcess.f90#L35-L60) adds saturation-excess groundwater above ground elevation to `ch_stor`. Afterward, [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L175-L208) overwrites `ch_stor` from `tot_stor` when partitioning post-routing storage and still deducts conventional transmission loss while setting `ch_wat_d(ich)%seep = 0.` (the separate recharge hydrograph assignment remains commented out in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L494-L498)).

Inputs and state used on this page:

- Gridded groundwater switch: `bsn_cc%gwflow`. [gwflow](../../../introduction-1/basin-1/codes.bsn/gwflow.md) (`1` enables gridded exchange)
- Canal, tile & saturation-excess flags: `gw_canal_flag`, `gw_tile_flag`, `gw_satx_flag`. [codes.gw](../../../introduction-1/gwflow/codes.gw/README.md) ([canal](../../../introduction-1/gwflow/codes.gw/canal.md), [tile](../../../introduction-1/gwflow/codes.gw/tile.md), [satx](../../../introduction-1/gwflow/codes.gw/satx.md))

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Daily aquifer baseflow depth $B$ | `aqu_d(iaq)%flo` | Computed in [Groundwater Baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md) (mm) |
| Target contributing length $L_{\text{target}}$ | `contrib_len` | `aq_ch(iaq)%len_tot * aqu_d(iaq)%flo / aqu_dat(iaq)%bf_max` (km) |
| Linked channel network $L_{\text{net}}$ | `aq_ch(iaq)%len_tot` | Sum of reach lengths in [aqu_cha.lin](../../../introduction-1/connectivity/aqu_cha.lin.md) (km) |
| Reference baseflow $B_{\text{ref}}$ | `aqu_dat(iaq)%bf_max` | [flo_max](../../../introduction-1/aquifers/aquifer.aqu/flo_max.md) (mm) |
| Streambed exchange rate $Q_{\text{bed}}$ | `Q` | Calculated signed Darcy exchange in `gwflow_channel_exch` ($\text{m}^3/\text{d}$) |
| Bed conductivity $K_{\text{bed}}$ and thickness $b_{\text{bed}}$ | `gw_chan_info(chan_id)%hydc(k)`, `%thck(k)` | [chancell.gw](../../../introduction-1/gwflow/chancell.gw/README.md) (m/d, m) |
| Contact area $A_{\text{bed}}$ | `chan_width * chan_length` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) (m) × [chan_length](../../../introduction-1/gwflow/chancell.gw/chan_length.md) (m) |
| Driving head $\Delta H$ | `head_diff` | Difference between `gw_head` and `bed_elev` or `chan_stage` (m); `bed_elev` is [bed_elev](../../../introduction-1/gwflow/chancell.gw/bed_elev.md) less the calibration offset `gw_bed_change`, and `chan_stage` adds the bankfull depth [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), or the zone depth from [chan_depth.gw](../../../introduction-1/gwflow/chan_depth.gw/README.md) when that option is active |

### Changes from SWAT 2009

SWAT 2009 routed shallow-aquifer discharge to the main channel of its subbasin and used a storage threshold to start baseflow. SWAT+ delegates the lumped recession calculation to [Groundwater Baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md) and allows aquifer objects to supply reaches through configured connections, including a daily allocation across a linked network. The gridded option adds head-driven exchange at individual stream cells.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, chapter 2:4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Bailey, R.T., K. Bieger, J.G. Arnold, and D.D. Bosch. 2020. A new physically-based spatially-distributed groundwater flow module for SWAT+. _Hydrology_ 7(4):75. [DOI](https://doi.org/10.3390/hydrology7040075).
- Arnold, J.G., P.M. Allen, and G. Bernhardt. 1993. A comprehensive surface-groundwater flow model. J. Hydrol. 142:47-69.
