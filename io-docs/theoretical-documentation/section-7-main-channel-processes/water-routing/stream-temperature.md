# Stream Temperature

Stream temperature depends on upstream inflow, local contributions and heat exchange with the atmosphere. Different flow sources can have different temperatures because they respond to air temperature over different time scales.

### Source Code Implementation

[ch_temp](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L127-L179) uses mean air temperature for its default estimate and combines eligible upstream inflows by flow where available. [ch_temp](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L215-L248) collects local flow contributions. [ch_temp](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L324-L355) combines local components, mixes local and upstream water and applies a safeguard for abrupt local temperature changes. [ch_temp](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L361-L405) estimates equilibrium temperature using air and water conditions, wind and radiation. [ch_temp](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L425-L451) applies the travel-time-dependent heat exchange and stores the result for downstream flow and output.

Configuration is described in [Stream temperature settings](../../../introduction-1/channels/temperature.cha/README.md) and [riparian shade factors](../../../introduction-1/channels/shade_factor.shf/README.md).

The source currently mixes the local water-yield depth with upstream and groundwater flow rates in parts of the temperature weighting. Raw station temperatures can also enter lagged averages. See [ch_temp](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L215-L241) and [ch_temp](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L295-L351) for the implementation details recorded in the model issues log.

### Related literature

[Peters et al. (2025)](https://doi.org/10.1002/hyp.70059), equation (2), express the local temperature as thermal load divided by water yield, with flow quantities on the same volume-per-time basis. Their model separates local temperature, upstream mixing and travel-time heat exchange.
