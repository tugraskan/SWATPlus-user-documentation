# Impoundment Water Routing

Impoundments receive inflow and precipitation, store water, and release water downstream. Evaporation and seepage can further reduce storage. Reservoir and HRU wetland balances use different source areas and release pathways.

* [Reservoirs](reservoirs/README.md)
* [Wetlands and paddies](ponds-wetlands/README.md)

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L138-L205) applies reservoir releases and the surface-water balance. [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L70-L139) adds precipitation and irrigation and calculates seepage for HRU surface storage. [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L205) releases water through the configured wetland or paddy outlet.

### Changes from SWAT 2009

Historical ponds and potholes are covered through the current reservoir and HRU surface-storage pathways. The detailed SWAT 2009 pothole equations are retired from this chapter.
