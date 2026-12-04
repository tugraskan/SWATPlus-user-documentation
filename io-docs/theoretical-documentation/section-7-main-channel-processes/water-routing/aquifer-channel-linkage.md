# Aquifer–Channel Linkage

An aquifer object may distribute its baseflow among linked channels. As its baseflow increases, the contributing length can include more of the linked reaches. In the contributing set, flow is partitioned by channel length.

* [Aquifer baseflow](../../section-2-hydrology/chapter-2-4-groundwater/2-4.2-shallow-aquifer/2-4.2.3-groundwater-base-flow.md)

### Source Code Implementation

[aqu2d_init](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu2d_init.f90#L23-L77) links channels, sorts them by contributing area and accumulates the remaining channel length. [aqu_1d_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L282-L304) estimates contributing length from baseflow relative to the maximum baseflow parameter and calculates a flow fraction for each contributing reach. [sd_channel_control3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L118-L143) adds that share to each receiving channel and clears the fraction after use. The gridded groundwater exchange pathway has its own calculation.

If linked groundwater is added when the incoming channel hydrograph is zero, [sd_channel_control3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L121-L128) divides by that zero incoming volume while rescaling the timestep inflow array. This is a source-level finding.
