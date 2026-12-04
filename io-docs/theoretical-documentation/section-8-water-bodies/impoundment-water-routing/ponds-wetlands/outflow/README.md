# Wetland Outflow

Stored wetland water can be released according to a decision table or, for paddies, routed through a weir. The resulting volume contributes to surface outflow from the HRU.

* [Wetland and paddy outlet calculations](wetland-outflow.md)

### Source Code Implementation

[wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L205) chooses the paddy weir or general release routine. It converts outflow to depth over the HRU and in sub-daily simulations distributes the calculated depth across the timestep array.
