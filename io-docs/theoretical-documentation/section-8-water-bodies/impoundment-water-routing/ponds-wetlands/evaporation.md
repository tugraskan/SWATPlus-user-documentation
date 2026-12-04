# Wetland Evaporation

Potential evaporation from ponded water declines as vegetation shades the water surface. The ponded-water calculation uses the wetland evaporation coefficient and a linear decline with leaf area index to a cutoff of 4.

* [Evaporation from ponded water](../../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.4-evaporation-from-ponded-water.md)

### Source Code Implementation

[et_act](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L146) sets the ponded evaporation demand. [et_act](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L184-L198) caps its removal at available stored water and records the volume in the wetland balance. The HRU invokes actual evapotranspiration before its wetland update ([hru_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L302-L338)).

See [Wetland evaporation coefficient](../../../../introduction-1/wetlands/hydrology.wet/evap.md) for setup.

A source-indexing issue can change the coefficient used for evaporation. [et_act](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L145) indexes the coefficient with the wetland hydrology database record. [wet_initial](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L77-L85) stores the corresponding hydrology data by HRU index.
