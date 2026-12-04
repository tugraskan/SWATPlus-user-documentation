# Channel Sediment Routing

Channel sediment routing tracks incoming load, deposition in the floodplain or bed, and new sediment from channel banks and bed. Stream velocity and geometry influence which terms dominate.

* [Sediment routing in stream channels](sediment-routing-in-stream-channels/README.md)
* [Bank and bed erosion and floodplain deposition](bank-bed-erosion-and-floodplain-deposition.md)

### Source Code Implementation

[sd_channel_control3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L164-L170) calls [sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L81-L97) before hydraulic routing. The sediment routine derives depth, velocity and travel time from the rating curve and updates the hydrograph for the sediment terms.

### Changes from SWAT 2009

The active simplified-channel calculation supersedes the historical channel cover, erodibility, and downcutting pages. Channel dimensions used for the rating curve remain separate from the calculated erosion volumes.
