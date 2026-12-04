# Reservoir Surface Area

Reservoir surface area varies with stored water volume according to a power curve.

$$A=kV^b$$

where $A$ is area in ha, $V$ is stored volume in m$^3$, $b$ is dimensionless and $k$ gives the conversion to ha for the chosen $b$. The principal and emergency spillway points provide the reference volumes and areas.

### Source Code Implementation

[res_initial](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L58-L84) computes the geometry exponent and coefficient and limits the exponent to 0.9, with fallbacks for unsuitable input points. The two raw release-smoothing fields are kept separately from these derived geometry coefficients. [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L201-L205) recalculates area after the balance and sets it to zero for an empty reservoir.

See [Reservoir hydrology](../../../../introduction-1/reservoirs/hydrology.res/README.md) for setup.
