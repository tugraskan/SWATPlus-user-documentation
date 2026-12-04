# Water-Body Sediment Mass Balance

Suspended sediment storage changes with the incoming load, deposition, and release. The model uses stored water volume to estimate a mixed sediment concentration before routing the outgoing load.

### Source Code Implementation

[res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L17-L44) resets the sediment store for nearly empty water bodies and applies settling to the concentration in covered cases. [res_sediment](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L55-L59) deducts the outgoing mass from suspended storage. In reservoirs, the incoming hydrograph is added to storage at [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L64).
