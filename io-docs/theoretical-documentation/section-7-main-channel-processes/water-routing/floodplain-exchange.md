# Floodplain Exchange

High flows can move water and sediment into the floodplain. The reach retains water above bankfull as floodplain storage. A separate overbank transfer can send part of the incoming hydrograph to connected wetland HRUs.

* [Floodplain sediment deposition](../sediment-routing/bank-bed-erosion-and-floodplain-deposition.md)

### Source Code Implementation

[sd_channel_surf_link](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_surf_link.f90#L17-L61) builds the connected floodplain HRU list. [sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L109-L153) estimates overbank flow and deposition. [sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) distributes available overbank flow to linked HRU wetlands with room below emergency volume, and reduces the channel inflow. The channel routing routine stores any remaining in-reach volume above bankfull separately ([ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L176-L186)).
