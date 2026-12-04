# Wetland Inflow

HRU ponded storage can receive water from precipitation, irrigation, and connected channel floodplains. The source of inflow determines where it enters the water balance.

* [Wetland precipitation](precipitation.md)

### Source Code Implementation

[wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L55-L81) adds precipitation and applied irrigation over the HRU area. [sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) can redirect channel overbank flow into a connected wetland up to its available emergency storage. [hru_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L328-L338) applies paddy irrigation when the water depth is below the management minimum.
