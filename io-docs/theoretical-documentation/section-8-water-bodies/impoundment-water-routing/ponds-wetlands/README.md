# Wetlands and Paddies

HRU wetlands and paddies store water at the surface of the land unit. Their water balance includes precipitation, irrigation, connected inflow, evaporation, seepage and release. Paddy and other wetland types use different outlet and area calculations.

* [Wetland inflow](inflow.md)
* [Precipitation](precipitation.md)
* [Evaporation](evaporation.md)
* [Wetland seepage](seepage.md)
* [Wetland surface area](surface-area.md)
* [Wetland outflow](outflow/README.md)

### Source Code Implementation

[wet_initial](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L125-L156) initializes principal and emergency volumes and outlet geometry. [hru_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L307-L347) links the wetland update to HRU evaporation, management, irrigation and soil infiltration. [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L55-L139) updates the ponded storage and [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L174-L205) applies the outlet rule.

### Changes from SWAT 2009

Ponded HRUs use the wetland and paddy surface-storage pathways. Separate historical pond and depression pages are consolidated into this chapter.
