# Wetland Seepage

Wetland seepage transfers water into the HRU soil profile. The conventional estimate uses inundated area and hydraulic conductivity. The accepted quantity is constrained by both ponded water and the amount the soil profile takes up.

### Source Code Implementation

[wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L97-L106) chooses gridded groundwater exchange or the conventional conductivity-times-area calculation, capped by stored water. [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L110-L139) tests incoming seepage against layer capacity, returns excess to ponded storage and records accepted seepage. [hru_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L345-L352) passes that depth into the wetland HRU soil-water pathway.
