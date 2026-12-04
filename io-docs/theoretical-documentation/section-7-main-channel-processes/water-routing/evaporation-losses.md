# Channel Evaporation Losses

Channel evaporation depends on evaporative demand and the water surface area represented by the channel.

$$E=\min\left(V_c,\frac{c_e\,\mathrm{PET}\,A_c}{1000}\right)$$

where $E$ and $V_c$ are evaporated and available channel volumes in m$^3$, $c_e$ is the channel evaporation coefficient, $\mathrm{PET}$ is potential evapotranspiration in mm, and $A_c$ is channel surface area in m$^2$.

### Source Code Implementation

[ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L210-L225) uses channel length times channel width as the active area approximation and limits evaporation to available channel storage. Wetland evapotranspiration is evaluated in the HRU pathway.
