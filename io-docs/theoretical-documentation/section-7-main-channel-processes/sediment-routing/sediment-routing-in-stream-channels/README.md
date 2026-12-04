# Sediment Routing in Stream Channels

Channel sediment changes as incoming sediment deposits and eroded bank and bed material enters the flow. Floodplain deposition is linked to overbank flow. Bank and bed erosion respond to velocity and the channel properties.

* [Bank and bed erosion and floodplain deposition](../bank-bed-erosion-and-floodplain-deposition.md)

### Source Code Implementation

[sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137-L162) removes a portion of incoming sediment during overbank flow. [sd_channel_sediment3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L209-L300) estimates bank erosion, immediate deposition and bed erosion from active channel parameters.

### Changes from SWAT 2009

The earlier Bagnold and legacy physics-based option pages are consolidated here. The active simplified-channel sediment terms are documented in the linked page.
