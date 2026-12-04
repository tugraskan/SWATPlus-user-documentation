# Chapter 7:1 Water Routing

Channel routing converts upstream and lateral inflows to downstream releases through a reach. It accounts for channel and floodplain storage, transmission losses and evaporation. Geometry and travel time vary with flow through the reach rating curve.

* [Channel characteristics](channel-characteristics.md)
* [Channel water balance](channel-water-balance.md)
* [Flow rate and velocity](flow-rate-and-velocity.md)
* [Muskingum routing](muskingum-routing-method.md)
* [Variable storage routing](variable-storage-routing-method.md)
* [Transmission losses](transmission-losses.md)
* [Evaporation losses](evaporation-losses.md)
* [Floodplain exchange](floodplain-exchange.md)
* [Aquifer–channel linkage](aquifer-channel-linkage.md)
* [Stream temperature](stream-temperature.md)

### Source Code Implementation

[sd_channel_control3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L118-L170) assembles channel inputs before [ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L89-L190) applies the selected routing equation. The routine then deducts channel losses and reports storage terms ([ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L251)).

### Changes from SWAT 2009

The old bank-storage return equation is superseded in this documentation by the active transmission-loss and groundwater-exchange pathways.
