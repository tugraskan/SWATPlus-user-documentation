# Channel Water Balance

Reach storage increases with routed and lateral inputs and decreases with downstream outflow, seepage and evaporation. Overbank water can occupy floodplain storage or enter connected wetlands. These are separate stores in the model.

* [Floodplain exchange](floodplain-exchange.md)

### Source Code Implementation

[sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L100-L106) adds direct precipitation before routing. [sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L182-L205) can divert some incoming water to connected wetlands. [ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L159-L190) releases water and allocates remaining reach storage up to bankfull to the channel and the remainder to the floodplain. [ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L251) deducts channel-bed loss and evaporation and reports channel, floodplain and linked-wetland storage.
