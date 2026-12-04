# Reservoir Seepage

With the conventional seepage option, seepage uses reservoir area and the hydraulic conductivity of the bottom.

$$V_L=240KA$$

where $V_L$ is daily seepage volume in m$^3$, $K$ is conductivity in mm h$^{-1}$, and $A$ is area in ha. The factor 240 accounts for 24 hours and 10 m$^3$ per mm per ha.

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L169-L175) uses this calculation when gridded groundwater is off and delegates exchange to the gridded module when it is active. [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L188-L198) bounds a positive seepage loss by water remaining after evaporation.
