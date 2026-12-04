# Reservoir Evaporation

Potential evaporation volume is proportional to the reservoir surface area and the day's potential evapotranspiration.

$$V_E=10\,c_e \mathrm{PET}\,A$$

where $V_E$ is evaporation in m$^3$, $c_e$ is the reservoir evaporation coefficient, $\mathrm{PET}$ is in mm and $A$ is area in ha. Actual evaporation is limited to the water remaining after release.

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L169-L170) makes the initial evaporation estimate. [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178-L192) adds precipitation, deducts release and limits evaporation by reducing it whenever the deduction would make storage negative.

See [Reservoir evaporation coefficient](../../../../introduction-1/reservoirs/hydrology.res/evap_co.md) for setup.
