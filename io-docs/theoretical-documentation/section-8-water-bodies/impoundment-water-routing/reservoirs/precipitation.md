# Reservoir Precipitation

Direct precipitation adds water in proportion to the reservoir surface area.

$$V_P=10\,P A$$

where $V_P$ is precipitation volume in m$^3$, $P$ is precipitation depth in mm, and $A$ is the reservoir area in ha.

* [Reservoir surface area](surface-area.md)

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L169-L178) uses precipitation at the matched weather station and the existing reservoir surface area. The updated storage area is calculated later in the same balance.
