# Section 7 Main Channel Processes

Channels convey water, sediment and other transported material through the stream network. The water-routing calculation represents channel and floodplain storage. Aquifer and wetland connections can exchange water with the channel network.

* [Water routing](water-routing/README.md)
* [Sediment routing](sediment-routing/README.md)
* [In-stream nutrient processes](in-stream-nutrient-processes/README.md)
* [In-stream pesticide transformations](in-stream-pesticide-transformations/README.md)
* [Bacteria routing](bacteria-routing/README.md)

### Source Code Implementation

[sd_channel_control3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L110-L170) adds connected inflows and performs sediment and water routing. The main-channel object is the simplified channel object. The hydraulic and sediment processes are described in the linked chapters.
