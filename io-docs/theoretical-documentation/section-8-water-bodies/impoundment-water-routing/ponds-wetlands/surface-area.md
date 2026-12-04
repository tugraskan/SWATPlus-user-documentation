# Wetland Surface Area

Wetland inundation can expand as ponded volume increases. The wetted surface area is derived from a volume relation for non-paddy wetlands. Paddy storage uses its configured area treatment.

### Source Code Implementation

[wet_initial](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L205-L216) initializes wetland area from the input fraction and storage relation. At runtime [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L83-L97) calculates an inundated fraction from the current volume, bounds it between 0.01 and 1, and multiplies by HRU area on the non-paddy path. The runoff depth and precipitation calculations use the full HRU area.

See [Wetland hydrology](../../../../introduction-1/wetlands/hydrology.wet/README.md) for setup.
