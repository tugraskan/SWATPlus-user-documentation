# Aquifer-Channel Linkage

Groundwater can sustain streamflow between storms. A lumped aquifer represents this contribution as baseflow released from a single water store. A gridded aquifer resolves groundwater head along a reach, so one part of the reach can gain water while another loses it.

#### Baseflow from a lumped aquifer

When the water table is shallow enough to supply the channel, the potential daily discharge blends yesterday's baseflow and today's aquifer recharge. A small recession constant gives yesterday's discharge more weight and slows the decline during dry weather.

$$
B_{\text{pot}} = B_{\text{prev}} \exp(-\alpha\Delta t) + R \left[1-\exp(-\alpha\Delta t)\right] \qquad \text{2:4.2.9}
$$

where:
- $B_{\text{pot}}$ is potential baseflow depth for the day (mm)
- $B_{\text{prev}}$ is the previous day's baseflow depth (mm)
- $R$ is the recharge depth entering the aquifer during the day (mm)
- $\alpha$ is the baseflow recession constant (per day)
- $\Delta t$ is the daily time step (1 day)

The inherited equation describes the recession calculation. Actual discharge is zero when the water table is deeper than the discharge threshold. Otherwise, the model bounds discharge between zero and available aquifer storage and deducts it from storage. A millimetre of baseflow over one hectare supplies 10 cubic metres of water.

One linkage method allows more of the channel network to receive baseflow on wetter days. It estimates the length of network that can receive discharge from the ratio of daily baseflow to a reference baseflow.

$$
L_{\text{target}}=L_{\text{net}}\frac{B}{B_{\text{ref}}}
$$

where $L_{\text{target}}$ is the target contributing length (km), $L_{\text{net}}$ is total linked channel length (km), $B$ is today's aquifer baseflow depth (mm), and $B_{\text{ref}}$ is the reference daily baseflow depth (mm).

The procedure ranks reaches by drainage area. It starts with the smallest drainage area whose remaining length in the ranking fits within the target, then includes that whole reach and all later reaches in the ranking. Each selected reach receives a share of the aquifer hydrograph proportional to its length among selected reaches. The reference discharge sets the scale for network expansion. Daily aquifer discharge can exceed it. The receiving reach adds its share of water and transported mass to the incoming hydrograph before routing.

#### Exchange with a gridded aquifer

A stream gains water where groundwater head exceeds the stream surface elevation. It loses water where groundwater head is lower. The bed limits exchange, so a thicker or less permeable bed passes less water for the same difference in head. Where the water table is below the bed, the model uses water depth as the driving head for stream leakage.

$$
Q_{\text{bed}}=K_{\text{bed}} A_{\text{bed}}\frac{\Delta H}{b_{\text{bed}}}
$$

where:
- $Q_{\text{bed}}$ is the potential signed exchange rate (cubic metres per day, positive into groundwater)
- $K_{\text{bed}}$ is bed hydraulic conductivity (metres per day)
- $A_{\text{bed}}$ is the contact area (square metres)
- $\Delta H$ is the signed driving head (metres)
- $b_{\text{bed}}$ is bed thickness (metres)

The contact area is reach width times the length of stream in the cell. The daily calculation limits transfer to water available on the supplying side. Canal seepage provides a separate exchange path. Tile drains deliver groundwater to streams when the water table rises above drain elevation, and groundwater above the land surface can enter a connected reach as saturation-excess flow.

### Source Code Implementation

#### Aquifer discharge and reach allocation

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L300-L303) dispatches aquifers without spatial definition elements to the 1D routine. [`aqu_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_initial.f90#L165-L169) precomputes `alpha_e = Exp(-aqu_dat(iaq)%alpha)`. [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L104-L120) uses the water-table depth test `dep_wt <= flo_min`, computes and bounds daily baseflow, and converts the discharge to cubic metres over the aquifer area. Ordinary object connections transfer the specified fraction of a donor hydrograph to the receiver in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L184-L211).

For the additional geomorphic linkage, [`aqu2d_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_read.f90#L28-L70) reads `aqu_cha.lin`. [`aqu2d_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_init.f90#L23-L78) assigns reach pointers, sorts channel records by drainage area, and computes remaining lengths. When `db_mx%aqu2d > 0`, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L280-L304) sets the fractions and saves the day's discharge hydrograph for subsequent distribution. A positive `bf_max` is required for the length ratio because the division has no local zero guard.

The initialization sets each reach's `aqu_link_ch` before sorting the records in `aq_ch(iaq)%ch` and leaves that pointer unchanged. If the file order changes during the sort, a reach can therefore pick up another reach's fraction. The initialization also uses `ob(iob)%props` directly to look up channel length. The normal geometry setup in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83) resolves the hydrology-sediment record through `sd_dat(idat)%hyd` first.

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L118-L143) takes the positive `flo_fr`, computes the daily aquifer contribution `aqu_inflo`, adds the scaled hydrograph to `ht1`, and clears the fraction after use. It also adds proportional salt and constituent loads to `hcs1` here. For projects with constituents, the later assignment from `obcs(icmd)%hin(1)` replaces that working hydrograph before routing, as shown in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L159-L175). The fraction test guards the branch, while `rto = aqu_inflo / ht1%flo` has no guard on the original channel inflow. A dry incoming hydrograph can therefore produce a non-finite factor when the routine rescales `ob(icmd)%tsin`.

#### Gridded exchange and channel routing

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L145-L170) calls the following routines when `bsn_cc%gwflow == 1`, after the linked-aquifer addition and before sediment and flow routing.

- [`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_channel_exch.f90#L45-L111) exchanges water between channel storage and active cells. It uses channel stage minus groundwater head when head is between the bed and stage, channel depth below the bed, and a negative signed flux above stage. Exact equality with the bed or the stage leaves the initial exchange rate at zero. It updates cell storage and head and applies the opposite volume change to `ch_stor`.
- [`gwflow_canal.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_canal.f90#L55-L64) gates canal exchange. [`gwflow_canal.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_canal.f90#L95-L148) computes a signed exchange during active canal days. Seepage is removed from the supplying channel's storage. The reverse branch deducts discharge from groundwater storage without adding that volume to channel storage in this exchange block.
- [`gwflow_tile.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_tile.f90#L29-L64) transfers water from cells with head above the tile drain into channel storage when tile exchange is enabled.
- [`gwflow_satexcess.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gwflow_satexcess.f90#L35-L60) adds groundwater above land surface to channel storage when saturation-excess transfer is enabled.

These routines work on channel storage. [`ch_rtmusk.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L175-L208) can replace that storage during routing, then deduct conventional transmission loss even when the gridded option forces the conventional seepage report to zero. The assignment that would send transmission loss through the separate recharge hydrograph is commented out in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L494-L498).

| Input | How SWAT+ uses it |
| --- | --- |
| [`aqu_cha.lin`](../../../introduction-1/connectivity/aqu_cha.lin.md) | Names 1D aquifers and their linked main channels for geomorphic allocation. |
| [`flo_max`](../../../introduction-1/aquifers/aquifer.aqu/flo_max.md) | Supplies `aqu_dat(iaq)%bf_max`, the reference daily baseflow depth in mm used in the contributing-length calculation. |
| [`gwflow`](../../../introduction-1/basin-1/codes.bsn/gwflow.md) | Setting `1` invokes the gridded exchange routines from the routed channel controller. |

### Changes from SWAT 2009

SWAT 2009 routed shallow-aquifer discharge to the main channel of its subbasin and used a storage threshold to start baseflow. SWAT+ retains the daily recession calculation in equation 2:4.2.9 with a water-table depth threshold and an explicit storage cap. Aquifer objects can supply reaches through configured connections, including a daily allocation across a linked network. The gridded option adds head-driven exchange at individual stream cells. [SWAT 2009 Theoretical Documentation, Chapter 2:4](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=197)

### Related literature

- Bailey et al. (2020) describe the SWAT+ gridded groundwater model and the streambed conductance formulation for exchange. [A New Physically-Based Spatially-Distributed Groundwater Flow Module for SWAT+](https://doi.org/10.3390/hydrology7040075)
